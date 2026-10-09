#!/usr/bin/env python3
"""Build only this comparison edition; never modify chapter sources or base EPUBs."""

from pathlib import Path
import argparse
import hashlib
import html
import importlib.util
import json
import re
import subprocess
import sys
import uuid
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ARCHIVE = HERE.parent / "archive/book-i-before-acceptance-2026-10-05"


def baseline_path(path):
    """Resolve pre-acceptance Book I sources without reading the promoted book."""
    path = path.resolve()
    original = HERE.parent / "book-i-collapse"
    if ARCHIVE.exists():
        if path.is_relative_to(original):
            return ARCHIVE / "book-i-collapse" / path.relative_to(original)
        if path == HERE.parent / "EMERGENCE-BOOK-I.epub":
            return ARCHIVE / path.name
    return path


SOURCE = baseline_path(HERE.parent / "book-i-collapse")
BASE = baseline_path(HERE.parent / "EMERGENCE-BOOK-I.epub")
OUT = HERE / "COLLAPSE-COMBINED-TRIAL.epub"
H = "http://www.w3.org/1999/xhtml"
OPF = "http://www.idpf.org/2007/opf"
DC = "http://purl.org/dc/elements/1.1/"
NS = {"h": H, "opf": OPF, "dc": DC}
TITLE = "Collapse — neighbourhood and Sidetone trial"

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("chapter_tools", HERE.parent / "extract-chapters.py")
chapter_tools = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chapter_tools)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def protected_sources():
    baseline = json.loads((HERE / "comparison-manifest.json").read_text())
    for entry in baseline["protected_files"]:
        assert sha(baseline_path(ROOT / entry["path"])) == entry["sha256"], entry["path"]
    return baseline


def page(title, content, kind="chapter"):
    return (f'<?xml version="1.0" encoding="utf-8"?>\n'
            f'<html xmlns="{H}" xmlns:epub="http://www.idpf.org/2007/ops" '
            f'lang="en-GB" xml:lang="en-GB"><head><title>{html.escape(title)}</title>'
            '<link rel="stylesheet" type="text/css" href="style.css"/></head>'
            f'<body class="{kind}" epub:type="{"chapter" if kind == "chapter" else "bodymatter"}">'
            f'{content}</body></html>')


def render(md):
    fragment = chapter_tools.pandoc(md, chapter_tools.MARKDOWN, "html")
    body = ET.fromstring("<body>" + fragment + "</body>")
    for p in body.findall("p"):
        if "".join(p.itertext()).strip() == "* * *":
            p.set("class", "scene-break")
    if len(body) > 1 and body[1].tag == "p" and body[1].find("em") is not None:
        body[1].set("class", "dateline")
    return "".join(ET.tostring(child, encoding="unicode") for child in body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-thursday-room", action="store_true",
                        help="Write a separate omission comparison; preserve the combined edition")
    args = parser.parse_args()
    omit = args.omit_thursday_room
    out = HERE / "COLLAPSE-WITHOUT-THURSDAY-ROOM.epub" if omit else OUT
    markdown_out = HERE / ("BOOK-I-WITHOUT-THURSDAY-ROOM.md" if omit else "COMBINED-BOOK-I.md")
    manifest_out = HERE / ("without-thursday-room-manifest.json" if omit else "combined-manifest.json")
    edition_title = "Collapse — without The Thursday room" if omit else TITLE
    edition_label = "Comparison trial: without The Thursday room" if omit else "Neighbourhood and Sidetone trial"
    comparison_paths = [OUT, HERE / "COMBINED-BOOK-I.md", HERE / "combined-manifest.json"] if omit else []
    comparison_hashes = {path: sha(path) for path in comparison_paths}
    baseline = protected_sources()
    source_manifest = json.loads((SOURCE / "manifest.json").read_text())
    by_name = {d["file"]: d for d in source_manifest["documents"]}
    by_path = {(SOURCE / name).resolve(): doc for name, doc in by_name.items()}
    order = []
    for doc in source_manifest["documents"]:
        if doc["file"] == "034-movement-iv.md":
            break
        candidate = HERE / "context" / doc["file"]
        order.append((candidate if candidate.exists() else SOURCE / doc["file"], doc))
    for relative in baseline["reading_order"]:
        path = baseline_path(HERE / relative)
        if omit and path.name == "04-the-thursday-room.md":
            continue
        doc = by_path.get(path) or by_name.get(path.name)
        order.append((path, doc))
        if path.name == "037-the-white-margin.md":
            order.append((HERE / "05-mostly-money-at-the-moment.md", None))

    files, documents, markdowns = {}, [], []
    chapter_number = 0
    with zipfile.ZipFile(BASE) as source:
        files["EPUB/style.css"] = source.read("EPUB/style.css")
        files["META-INF/container.xml"] = source.read("META-INF/container.xml")
        for path, doc in order:
            md = path.read_text().strip()
            kind = doc["kind"] if doc else "chapter"
            if kind == "chapter":
                chapter_number += 1
                title = re.sub(r"^# (?:\d+\. )?", "", md.splitlines()[0])
                md = re.sub(r"^# [^\n]+", f"# {chapter_number}. {title}", md, count=1)
                title = f"{chapter_number}. {title}"
                href = f"chapter-{chapter_number:02}.xhtml"
                xhtml = page(title, render(md))
                chapter_tools.verify(xhtml, md, title)
            else:
                href = Path(doc["source"]).name
                title = doc["title"]
                xhtml = source.read(doc["source"]).decode()
                chapter_tools.verify(xhtml, md, title)
                if kind == "front matter":
                    xhtml = xhtml.replace('</body>', f'<p class="subtitle">{edition_label}<br/>4 October 2026</p></body>')
            files["EPUB/" + href] = xhtml.encode()
            markdowns.append(md)
            documents.append({"source": str(path.relative_to(ROOT)), "sha256": sha(path),
                              "kind": kind, "title": title, "href": href})

        assert chapter_number == (43 if omit else 44)
        titles = [d["title"] for d in documents]
        pos = titles.index("32. The white margin")
        assert titles[pos + 1:pos + 4] == ["33. Mostly money at the moment", "34. The winter hours", "35. At the school"]
        assert not any(t.endswith("After six") or t.endswith("Before the next decision") for t in titles)
        assert any(t.endswith("The Thursday room") for t in titles) != omit

        uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "emergence-combined-trial:" + "".join(d["sha256"] for d in documents)))
        package = ET.fromstring(source.read("EPUB/content.opf"))
        package.find("opf:metadata/dc:title", NS).text = edition_title
        package.find("opf:metadata/dc:identifier", NS).text = uid
        metadata = package.find("opf:metadata", NS)
        for meta in metadata.findall("opf:meta", NS):
            if meta.get("property") == "dcterms:modified":
                meta.text = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        ET.SubElement(metadata, f"{{{DC}}}description").text = "Provisional full Book I comparison edition. Not an approved replacement."
        manifest = package.find("opf:manifest", NS)
        manifest.clear()
        spine = package.find("opf:spine", NS)
        spine.clear()
        spine.set("toc", "ncx")
        for i, d in enumerate(documents):
            ET.SubElement(manifest, f"{{{OPF}}}item", {"id": f"d{i}", "href": d["href"], "media-type": "application/xhtml+xml"})
            ET.SubElement(spine, f"{{{OPF}}}itemref", {"idref": f"d{i}", "linear": "yes"})
        for identifier, href, mime in [("nav", "nav.xhtml", "application/xhtml+xml"), ("ncx", "toc.ncx", "application/x-dtbncx+xml"), ("css", "style.css", "text/css")]:
            attrs = {"id": identifier, "href": href, "media-type": mime}
            if identifier == "nav":
                attrs["properties"] = "nav"
            ET.SubElement(manifest, f"{{{OPF}}}item", attrs)
        ET.SubElement(spine, f"{{{OPF}}}itemref", {"idref": "nav", "linear": "no"})
        ET.register_namespace("", OPF)
        ET.register_namespace("dc", DC)
        files["EPUB/content.opf"] = ET.tostring(package, encoding="utf-8", xml_declaration=True)

    nav, ncx, in_movement = [], [], False
    sequence = 0
    for d in documents:
        if d["kind"] == "front matter":
            continue
        sequence += 1
        title = html.escape(d["title"])
        href = d["href"]
        point = f'<navPoint id="n{sequence}" playOrder="{sequence}"><navLabel><text>{title}</text></navLabel><content src="{href}"/>'
        link = f'<li><a href="{href}">{title}</a>'
        if d["kind"] == "movement":
            if in_movement:
                nav.append("</ol></li>")
                ncx.append("</navPoint>")
            nav.append(link + "<ol>")
            ncx.append(point)
            in_movement = True
        else:
            nav.append(link + "</li>")
            ncx.append(point + "</navPoint>")
    if in_movement:
        nav.append("</ol></li>")
        ncx.append("</navPoint>")
    files["EPUB/nav.xhtml"] = page("Contents", '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + "".join(nav) + '</ol></nav><nav epub:type="landmarks" hidden="hidden"><h2>Guide</h2><ol><li><a epub:type="titlepage" href="title.xhtml">Title</a></li><li><a epub:type="bodymatter" href="opening.xhtml">Opening</a></li></ol></nav>', "contents").encode()
    files["EPUB/toc.ncx"] = (f'<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/><meta name="dtb:depth" content="2"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head><docTitle><text>{html.escape(edition_title)}</text></docTitle><navMap>' + "".join(ncx) + '</navMap></ncx>').encode()

    # Validate every document and every internal package link before writing.
    for name, content in files.items():
        if name.endswith((".xml", ".opf", ".ncx", ".xhtml")):
            root = ET.fromstring(content)
            for node in root.iter():
                for key in ("href", "src"):
                    value = node.get(key)
                    if value and not re.match(r"[a-z]+:", value) and not value.startswith("#"):
                        target = str(Path(name).parent / value.split("#")[0])
                        assert target in files, (name, value)
    with zipfile.ZipFile(out, "w") as archive:
        archive.writestr("mimetype", b"application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for name, content in files.items():
            archive.writestr(name, content, compress_type=zipfile.ZIP_DEFLATED)
    full_text = "\n\n".join(markdowns) + "\n"
    markdown_out.write_text(full_text)
    protected_sources()
    for path, expected in comparison_hashes.items():
        assert sha(path) == expected, path
    report = {"status": "provisional full Book I comparison", "chapters": chapter_number,
              "movements": sum(d["kind"] == "movement" for d in documents),
              "words_including_headings": len(full_text.split()),
              "source_epub_sha256": sha(BASE), "epub_sha256": sha(out),
              "protected_files_unchanged": len(baseline["protected_files"]),
              "text_and_structure_verified": True, "internal_links_verified": True,
              "stylesheet_preserved": True, "documents": documents}
    if omit:
        report["omitted_chapter"] = "04-the-thursday-room.md"
        report["replacement"] = None
        report["preserved_comparison_files"] = {path.name: digest for path, digest in comparison_hashes.items()}
    manifest_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "documents"}, indent=2))
    print(out)


if __name__ == "__main__":
    main()
