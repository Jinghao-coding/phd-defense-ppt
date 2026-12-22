#!/usr/bin/env python3
"""Inspect a PPTX or POTX locally, without extracting files or opening Office."""

import argparse
import json
import math
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
from zipfile import BadZipFile, ZipFile


def local(name):
    return name.rsplit("}", 1)[-1]


def relationships(archive, problems):
    """Map part -> relationship ID -> (role, resolved internal part)."""
    links = {}
    external = 0
    names = set(archive.namelist())
    for path in sorted(names):
        if not path.endswith(".rels"):
            continue
        directory, filename = posixpath.split(path)
        owner = posixpath.join(posixpath.dirname(directory), filename[:-5])
        by_id = links.setdefault(owner, {})
        for rel in ET.fromstring(archive.read(path)):
            if rel.get("TargetMode") == "External":
                external += 1
                continue
            rid = rel.attrib["Id"]
            target = urlsplit(rel.attrib["Target"]).path
            part = posixpath.normpath(posixpath.join(posixpath.dirname(owner), target)).lstrip("/")
            if part not in names:
                part = unquote(part)
            if not target or part not in names:
                problems.append(f"Missing internal target in {path} ({rid})")
                continue
            if rid in by_id:
                problems.append(f"Duplicate relationship in {path} ({rid})")
            by_id[rid] = (rel.attrib["Type"].rsplit("/", 1)[-1], part)
    return links, external


def linked(links, owner, role):
    return next((p for k, p in links.get(owner, {}).values() if k == role), None)


def slide_order(root, links):
    """Use presentation order, even for reordered decks and hidden slides."""
    seen = set()
    for entry in root.findall("{*}sldIdLst/{*}sldId"):
        rid = next((v for k, v in entry.attrib.items() if k.endswith("}id")), "")
        kind, part = links.get(rid, ("", None))
        if kind != "slide" or part in seen:
            raise ValueError(f"Invalid or repeated slide relationship {rid!r}")
        seen.add(part)
        yield part


def note_text(archive, path):
    if not path:
        return ""
    result = []
    for shape in ET.fromstring(archive.read(path)).findall(".//{*}sp"):
        ph = shape.find("{*}nvSpPr/{*}nvPr/{*}ph")
        if ph is None or ph.get("type") != "body":
            continue
        for para in shape.findall("{*}txBody/{*}p"):
            result.append("".join("\n" if local(n.tag) == "br" else n.text or ""
                                  for n in para.iter() if local(n.tag) in ("t", "br")))
    return "\n".join(result)


def drawable(tree):
    """Count real objects, including groups but excluding shape-tree metadata."""
    for obj in tree:
        if local(obj.tag) in {"sp", "pic", "cxnSp", "grpSp", "graphicFrame", "contentPart"}:
            yield obj
        elif local(obj.tag) == "AlternateContent":
            branch = obj.find("{*}Choice")
            if branch is None:
                branch = obj.find("{*}Fallback")
            if branch is not None:
                yield from drawable(branch)


def descendants(nodes):
    for obj in nodes:
        yield obj
        if local(obj.tag) == "grpSp":
            yield from descendants(drawable(obj))


def outside(obj, width, height):
    # Only unrotated top-level objects with explicit coordinates. Borders and
    # inherited geometry, animation and text overflow require a visual review.
    xf = obj.find("{*}xfrm")
    if xf is None:
        xf = obj.find("{*}spPr/{*}xfrm")
    if xf is None:
        xf = obj.find("{*}grpSpPr/{*}xfrm")
    if xf is None or int(xf.get("rot", 0)):
        return False
    origin, size = xf.find("{*}off"), xf.find("{*}ext")
    if origin is None or size is None:
        return False
    x, y = int(origin.attrib["x"]), int(origin.attrib["y"])
    w, h = int(size.attrib["cx"]), int(size.attrib["cy"])
    return x < 0 or y < 0 or x + w > width or y + h > height


def font_summary(root):
    """Summarize explicit runs and defaults without guessing theme substitutions."""
    faces = set()
    sizes = set()
    for props in root.iter():
        if local(props.tag) not in {"rPr", "defRPr"}:
            continue
        if props.get("sz", "").isdigit():
            sizes.add(int(props.get("sz")) / 100)
        for face in props:
            if local(face.tag) in {"latin", "ea", "cs"} and face.get("typeface"):
                faces.add(face.get("typeface"))
    return {"families": sorted(faces), "sizes_pt": sorted(sizes)}


def figure_details(archive, links, path, objects, root, layout):
    """Report saved connector bindings, workbook references and explicit type."""
    names = {}
    for obj in objects:
        ident = obj.find("*/{*}cNvPr")
        if ident is not None and ident.get("id"):
            names[ident.get("id")] = ident.get("name", "")
    edges, charts = [], []
    for obj in objects:
        if local(obj.tag) == "cxnSp":
            edge = {}
            for side, tag in [("source", "stCxn"), ("target", "endCxn")]:
                endpoint = obj.find(".//{*}" + tag)
                ref = endpoint.get("id") if endpoint is not None else None
                edge[side] = None if ref is None else {"id": ref, "name": names.get(ref)}
            edges.append(edge)
        if local(obj.tag) != "graphicFrame":
            continue
        for chart in obj.findall(".//{*}chart"):
            rid = next((v for k, v in chart.attrib.items() if k.endswith("}id")), "")
            kind, part = links.get(path, {}).get(rid, ("", None))
            if kind != "chart" or not part:
                continue
            content = ET.fromstring(archive.read(part))
            book = linked(links, part, "package")
            charts.append({"part": part, "workbook": book, "fonts": font_summary(content)})
    return {
        "connectors": edges, "chart_data": charts,
        "slide_fonts": font_summary(root),
        "layout_fonts": font_summary(ET.fromstring(archive.read(layout))) if layout else None,
    }


def inspect(archive, require_notes=False, figures=False):
    errors = []
    names = archive.namelist()
    if len(set(names)) != len(names):
        raise ValueError("Archive contains duplicate part names")
    links, external = relationships(archive, errors)
    main = linked(links, "", "officeDocument")
    if not main:
        raise ValueError("No main document relationship")
    types = ET.fromstring(archive.read("[Content_Types].xml"))
    mime = next((v.get("ContentType", "") for v in types
                 if v.get("PartName", "").lstrip("/") == main), "")
    if not mime.endswith(("presentationml.presentation.main+xml",
                          "presentationml.template.main+xml")):
        raise ValueError("Expected a PPTX or POTX package")
    doc = ET.fromstring(archive.read(main))
    size = doc.find("{*}sldSz")
    if size is None:
        raise ValueError("No slide dimensions found")
    width, height = int(size.attrib["cx"]), int(size.attrib["cy"])
    if min(width, height) <= 0:
        raise ValueError("Invalid slide dimensions")
    divisor = math.gcd(width, height)
    layouts = {}
    masters = [name for role, name in links.get(main, {}).values() if role == "slideMaster"]
    for master in masters:
        for role, path in links.get(master, {}).values():
            if role == "slideLayout":
                data = ET.fromstring(archive.read(path)).find("{*}cSld")
                layouts[path] = (data.get("name") if data is not None else None) or path
    slides, notes = [], {}
    for i, path in enumerate(slide_order(doc, links.get(main, {})), 1):
        root = ET.fromstring(archive.read(path))
        tree = root.find("{*}cSld/{*}spTree")
        if tree is None:
            raise ValueError(f"Slide {i} has no object tree")
        layout = linked(links, path, "slideLayout")
        if layout not in layouts:
            errors.append(f"Slide {i} has no layout linked to a presentation master")
        top = list(drawable(tree))
        all_objects = list(descendants(top))
        notes[i] = note_text(archive, linked(links, path, "notesSlide"))
        hidden = root.get("show", "1").lower() in ("0", "false", "off")
        has_notes = bool(notes[i].strip())
        if require_notes and not hidden and not has_notes:
            errors.append(f"Slide {i} has no speaker notes")
        slides.append({
            "page": i, "hidden": hidden, "layout": layouts.get(layout),
            "notes": has_notes, "top_level": len(top),
            "group_members": len(all_objects) - len(top),
            "pictures": sum(local(n.tag) == "pic" for n in all_objects),
            "tables": sum(n.find(".//{*}tbl") is not None for n in all_objects
                          if local(n.tag) == "graphicFrame"),
            "charts": sum(n.find(".//{*}chart") is not None for n in all_objects
                          if local(n.tag) == "graphicFrame"),
            "outside_canvas": [index for index, node in enumerate(top, 1)
                               if outside(node, width, height)]
        })
        if figures:
            slides[-1]["figures"] = figure_details(archive, links, path, all_objects, root, layout)
    if not slides and "template" not in mime:
        errors.append("Presentation contains no slides")
    meta = []
    for part in ("docProps/core.xml", "docProps/app.xml"):
        if part in names:
            meta.extend(local(n.tag) for n in ET.fromstring(archive.read(part))
                        if local(n.tag) in ("creator", "lastModifiedBy", "Company", "Manager")
                        and (n.text or "").strip())
    result = {
        "format": "POTX" if "template" in mime else "PPTX",
        "size_emu": [width, height], "aspect": f"{width//divisor}:{height//divisor}",
        "masters": len(masters), "layouts": list(layouts.values()),
        "slide_count": len(slides), "external_relationships": external,
        "embeddings": sum("/embeddings/" in p and not p.endswith("/") for p in names),
        "identity_fields": meta, "slides": slides, "errors": errors
    }
    return result, notes


def changed_parts(before, after):
    """Compare uncompressed contents, ignoring only notes XML and edit metadata."""
    older, newer = set(before.namelist()), set(after.namelist())
    names = older | newer
    for name in sorted(names):
        if (name.endswith("/") or name in {"docProps/core.xml", "docProps/app.xml"}
                or re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", name)):
            continue
        if name not in older or name not in newer:
            yield name
            continue
        if before.getinfo(name).file_size != after.getinfo(name).file_size:
            yield name
            continue
        with before.open(name) as first, after.open(name) as second:
            while True:
                block = first.read(65536)
                if block != second.read(65536):
                    yield name
                    break
                if not block:
                    break


def verify(report, notes, archive, original, expected):
    errors = report["errors"]
    approved = {}
    if expected:
        data = json.loads(expected.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict) or not data:
            raise ValueError("Expected a nonempty JSON object mapping slide numbers to notes")
        for number, value in data.items():
            if not re.fullmatch("[1-9][0-9]*", number) or not isinstance(value, str):
                raise ValueError("Use positive integer slide numbers and string values")
            i = int(number)
            approved[i] = value.replace("\r\n", "\n").replace("\r", "\n")
            if notes.get(i) != approved[i]:
                errors.append(f"Slide {i} is absent or its speaker notes differ from approval")
        report["checked_notes"] = sorted(approved)
    if original:
        with ZipFile(original) as before:
            prior, old_notes = inspect(before)
            if prior["errors"]:
                raise ValueError("Original deck has structural errors. Inspect it separately.")
            changed = list(changed_parts(before, archive))
        report["changed_parts"] = changed
        if changed:
            errors.append(f"{len(changed)} protected package part(s) changed")
        pages = sorted(i for i in set(old_notes) | set(notes) if old_notes.get(i) != notes.get(i))
        report["changed_notes"] = pages
        if expected:
            for i in pages:
                if i not in approved:
                    errors.append(f"Unrequested speaker note change on slide {i}")


def display(info):
    print(f"{info['format']}  {info['aspect']}  {info['slide_count']} slides  "
          f"{info['masters']} masters  {len(info['layouts'])} layouts")
    print("Page  Top  Nested  Pictures  Tables  Charts  Notes  Layout")
    for s in info["slides"]:
        marker = " (hidden)" if s["hidden"] else ""
        if s["outside_canvas"]:
            marker += f"  Review bounds of objects {s['outside_canvas']}"
        print(f"{s['page']:4} {s['top_level']:4} {s['group_members']:7} {s['pictures']:9} "
              f"{s['tables']:7} {s['charts']:7} {('yes' if s['notes'] else '-'):>6}  "
              f"{s['layout']}{marker}")
    for key in ("external_relationships", "embeddings", "identity_fields", "checked_notes",
                "changed_parts", "changed_notes"):
        if key in info and info[key]:
            print(key, info[key])
    for error in info["errors"]:
        print("ERROR", error)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path, help="presentation or template to inspect")
    cli.add_argument("--json", action="store_true", help="write JSON to standard output")
    cli.add_argument("--figures", action="store_true",
                     help="include connector bindings, chart data parts and explicit fonts in JSON")
    cli.add_argument("--require-notes", action="store_true", help="require notes on visible slides")
    cli.add_argument("--notes-only", type=Path, metavar="ORIGINAL",
                     help="detect edits outside notes, apart from core/app metadata")
    cli.add_argument("--expect-notes", type=Path, metavar="APPROVED.json",
                     help="match notes exactly by one-based file order, including hidden slides")
    args = cli.parse_args()
    try:
        with ZipFile(args.file) as z:
            report, notes = inspect(z, args.require_notes, args.figures)
            verify(report, notes, z, args.notes_only, args.expect_notes)
    except (OSError, BadZipFile, ET.ParseError, ValueError, KeyError, RuntimeError) as exc:
        message = f"Cannot inspect input ({exc})"
        if args.json or args.figures:
            print(json.dumps({"errors": [message]}, ensure_ascii=False))
        else:
            print(message, file=sys.stderr)
        return 2
    if args.json or args.figures:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        display(report)
    return int(bool(report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
