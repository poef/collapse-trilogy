#!/usr/bin/env python3
"""Extract editing copies from the three supplied EPUBs; never overwrite edits.

Requires pandoc. Run from any directory. --check verifies the initial extraction
against the source EPUBs; after intentional edits it will report differences.
"""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent
BOOKS = [("I", "Collapse"), ("II", "Agency"), ("III", "Chrysalis")]
NS = {"opf": "http://www.idpf.org/2007/opf", "h": "http://www.w3.org/1999/xhtml"}
READER = "html-native_divs-native_spans"
MARKDOWN = "markdown-smart"


def pandoc(data, source, target):
    if source == READER:
        # Pandoc treats EPUB title pages as generated metadata and drops them.
        # Remove only these layout markers so their visible text is extracted.
        data = re.sub(r' class="(?:title|author|titlepage)"', "", data)
        data = data.replace(' epub:type="titlepage"', "")
    result = subprocess.run(
        ["pandoc", "-f", source, "-t", target, "--wrap=none"],
        input=data, text=True, capture_output=True, check=True,
    )
    if result.stderr:
        raise RuntimeError(result.stderr)
    return result.stdout


def normalize(node):
    # HTML IDs and presentational attributes do not change the manuscript.
    if isinstance(node, list):
        return [normalize(item) for item in node]
    if isinstance(node, dict):
        node = dict(node)
        if node.get("t") == "SoftBreak":
            return {"t": "Space"}
        if node.get("t") == "DefaultDelim":
            # HTML ordered lists have the same default delimiter as Markdown's 1.
            return {"t": "Period"}
        if node.get("t") == "Header":
            node["c"] = [node["c"][0], ["", [], []], node["c"][2]]
        return {key: normalize(value) for key, value in node.items()}
    return node


def verify(xhtml, markdown, label):
    source_ast = json.loads(pandoc(xhtml, READER, "json"))["blocks"]
    output_ast = json.loads(pandoc(markdown, MARKDOWN, "json"))["blocks"]
    if normalize(source_ast) != normalize(output_ast):
        raise ValueError(f"Text or formatting changed during conversion: {label}")
    # Independently compare the original XML's visible text with rendered MD.
    body = ET.fromstring(xhtml).find("h:body", NS)
    original = " ".join("".join(body.itertext()).split())
    rendered = ET.fromstring("<body>" + pandoc(markdown, MARKDOWN, "html") + "</body>")
    converted = " ".join("".join(rendered.itertext()).split())
    # Adjacent source block tags may have no intervening whitespace; compare
    # text without whitespace here, while AST comparison checks word boundaries.
    if re.sub(r"\s", "", original) != re.sub(r"\s", "", converted):
        raise ValueError(f"Original XHTML text differs: {label}")


def slug(title):
    title = re.sub(r"^\d+\.\s*", "", title)
    title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def content_type(roman, href):
    if href in ("EPUB/title.xhtml", "EPUB/text/title_page.xhtml", "EPUB/text/ch001.xhtml"):
        return "front matter"
    if "opening.xhtml" in href or "/before-" in href:
        return "opening" if roman == "I" else "recap"
    if "/movement-" in href or href in ("EPUB/text/aftermath.xhtml", "EPUB/text/coda.xhtml"):
        return "movement"
    if roman == "III" and href in [f"EPUB/text/ch{i:03}.xhtml" for i in (2, 13, 19)]:
        return "movement"
    return "chapter"


def extract(roman, title, check):
    source = ROOT / f"EMERGENCE-BOOK-{roman}.epub"
    folder = ROOT / f"book-{roman.lower()}-{title.lower()}"
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if not check and folder.exists():
        raise FileExistsError(f"Refusing to overwrite editing folder: {folder}")
    documents = []
    skipped = []
    files = {}
    with zipfile.ZipFile(source) as archive:
        container = ET.fromstring(archive.read("META-INF/container.xml"))
        package_path = next(x for x in container.iter() if x.tag.endswith("}rootfile")).get("full-path")
        package = ET.fromstring(archive.read(package_path))
        items = {item.get("id"): item for item in package.find("opf:manifest", NS)}
        for position, ref in enumerate(package.find("opf:spine", NS), 1):
            item = items[ref.get("idref")]
            href = str(PurePosixPath(package_path).parent / item.get("href"))
            if "nav" in item.get("properties", "").split():
                skipped.append({"source": href, "reason": "generated table of contents"})
                continue
            xhtml = archive.read(href).decode("utf-8")
            html = ET.fromstring(xhtml)
            headings = ["".join(x.itertext()) for x in html.iter()
                        if x.tag.rsplit("}", 1)[-1] in ("h1", "h2", "h3")]
            kind = content_type(roman, href)
            label = headings[0] if headings else "Opening"
            if kind == "front matter":
                label = "Title page" if href.endswith("title_page.xhtml") else "Title"
            if roman == "II" and kind == "chapter":
                label = next((h for h in headings if not re.match(r"^[IVX]+\. ", h)), label)
            filename = f"{len(documents):03d}-{slug(label)}.md"
            markdown = ((folder / filename).read_text() if check
                        else pandoc(xhtml, READER, MARKDOWN))
            verify(xhtml, markdown, href)
            files[filename] = markdown
            documents.append({
                "file": filename, "kind": kind, "title": label,
                "headings": headings, "source": href, "spine_position": position,
                "linear": ref.get("linear", "yes"),
                "source_sha256": hashlib.sha256(archive.read(href)).hexdigest(),
            })
    manifest = {"book": roman, "title": title, "series": "Emergence",
                "source_epub": "../" + source.name, "source_sha256": digest,
                "extracted": (json.loads((folder / "manifest.json").read_text())["extracted"]
                              if check else "2026-10-04"), "markdown_format": MARKDOWN,
                "documents": documents, "excluded": skipped}
    count = sum(d["kind"] == "chapter" for d in documents)
    if check:
        if json.loads((folder / "manifest.json").read_text()) != manifest:
            raise ValueError(f"Source or order differs from extraction manifest: {folder}")
        if set(p.name for p in folder.glob("*.md")) != set(files) | {"README.md"}:
            raise ValueError(f"Missing or extra Markdown files: {folder}")
    else:
        folder.mkdir()
        for filename, markdown in files.items():
            (folder / filename).write_text(markdown)
        (folder / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        readme = [f"# Book {roman} — {title}", "",
                  f"Editing source extracted from `../{source.name}` on 4 October 2026.", "",
                  f"{count} narrative chapters, plus front matter and movement material.",
                  "Edit the numbered Markdown files here. Numeric prefixes preserve EPUB",
                  "reading order; they are file-order numbers, not new chapter numbering.", "",
                  "`manifest.json` records the ordered files and their original EPUB entries.",
                  "It is the assembly order for a later build; exclude this README from the book.",
                  "If adding, removing or moving files, update the manifest and this index.", "",
                  "Text, paragraph structure, emphasis, heading levels and scene breaks were",
                  "checked against the original XHTML. Typography and layout controlled by CSS",
                  "remain in the source EPUB for the later production pass. Generated EPUB",
                  "navigation is excluded; all other reading-order documents are included.", ""]
        if roman == "II":
            readme += ["Movement I shares the Aftercare file; movements II, III and IV remain",
                       "at the ends of The Correction, The House Rests and Not One Statement,",
                       "respectively, exactly where the EPUB places them. V. Afterward is separate.", ""]
        if roman == "III":
            readme += ["Both existing title documents are retained, including the generated",
                       "title page's author credit ‘Auke’. Consolidating these belongs to the",
                       "later front-matter pass. The closing chapter includes the approved",
                       "removal of references to the title of Pieter's book.", ""]
        readme += ["## Reading order", ""]
        readme += [f"- [{d['file']}]({d['file']}) — {d['kind']}" for d in documents]
        (folder / "README.md").write_text("\n".join(readme) + "\n")
    assert hashlib.sha256(source.read_bytes()).hexdigest() == digest
    print(f"{folder.name}: {count} chapters; {len(documents)} documents; full text/structure verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--book", choices=[roman for roman, _ in BOOKS])
    args = parser.parse_args()
    for roman, title in BOOKS:
        if args.book is None or args.book == roman:
            extract(roman, title, args.check)
