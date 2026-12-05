"""Build the reversible V7 + memoir-frame reading experiment; never edit V7."""

from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / "manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md"
SOURCE_HASH = "e2a258065ef5be1d247850b46f59800bf70ce25a33e13103a0b7e03176bd5c5b"
ROMANS = ("I", "II", "III", "IV", "V")


def digest(data):
    return sha256(data).hexdigest()


def main():
    source_bytes = SOURCE.read_bytes()
    assert digest(source_bytes) == SOURCE_HASH, "Baseline has changed; inspect before rebuilding"
    source = source_bytes.decode("utf-8")
    assert source.startswith("# Emergence\n")
    reading = source.replace("# Emergence\n", "# Collapse\n", 1)
    frames = []
    standalone = ["# Collapse — movement introductions", "Memoir experiment, 28 October 2026. Movement I revised with author approval; movements II–V remain drafts."]

    for number, roman in enumerate(ROMANS, 1):
        path = HERE / f"{number:02d}-movement-{roman.lower()}.md"
        raw = path.read_bytes()
        frame = raw.decode("utf-8").strip()
        start = reading.index(f"# Movement {roman}\n")
        chapter = reading.index("\n## ", start) + 1
        block = (
            f"<!-- memoir-frame:{roman}:begin -->\n\n"
            + frame
            + '\n\n<div class="page-break"></div>\n\n'
            + f"<!-- memoir-frame:{roman}:end -->\n\n"
        )
        reading = reading[:chapter] + block + reading[chapter:]
        first_chapter = reading[chapter + len(block):].splitlines()[0][3:]
        standalone.extend([f"## Movement {roman}", frame])
        frames.append({
            "movement": roman,
            "file": path.name,
            "sha256": digest(raw),
            "words_including_dateline": len(frame.split()),
            "followed_by": first_chapter,
        })

    restored = re.sub(
        r"<!-- memoir-frame:([IV]+):begin -->\n\n.*?<!-- memoir-frame:\1:end -->\n\n",
        "", reading, flags=re.S,
    ).replace("# Collapse\n", "# Emergence\n", 1)
    assert restored.encode("utf-8") == source_bytes
    chapters = re.findall(r"^## .+$", source, re.M)
    assert re.findall(r"^## .+$", reading, re.M) == chapters
    assert len(chapters) == 47
    assert re.findall(r"^# Movement .+$", reading, re.M) == [f"# Movement {r}" for r in ROMANS]

    output = HERE / "COLLAPSE-BOOK-I-MEMOIR-TRIAL.md"
    output.write_text(reading, encoding="utf-8")
    (HERE / "INTRODUCTIONS.md").write_text("\n\n".join(standalone) + "\n", encoding="utf-8")
    manifest = {
        "status": "Separate experiment; revised Movement I introduction approved for this trial; movements II–V remain drafts",
        "date": "2026-10-28",
        "baseline": str(SOURCE.relative_to(ROOT)),
        "baseline_commit": "f9885e0",
        "baseline_sha256": SOURCE_HASH,
        "baseline_words_whitespace_including_markup": len(source.split()),
        "frame_words_including_datelines": sum(f["words_including_dateline"] for f in frames),
        "reading_copy_words_whitespace_including_markup_and_markers": len(reading.split()),
        "reading_copy": output.name,
        "reading_copy_sha256": digest(output.read_bytes()),
        "chapter_count": len(chapters),
        "movement_count": 5,
        "changes": ["Book title Emergence changed to current title Collapse", "Five marked frame insertions"],
        "checks": ["Removing frames and reversing title change reproduces V7 byte for byte", "All 47 chapter headings and their order preserved", "All five movement headings preserved"],
        "frames": frames,
    }
    if "--epub" in sys.argv:
        epub = HERE / "COLLAPSE-BOOK-I-MEMOIR-TRIAL.epub"
        subprocess.run([
            "pandoc", str(output), "--from=markdown", "--to=epub3",
            "--metadata=title:Collapse — chronological memoir trial",
            "--metadata=author:Auke van Slooten", "--metadata=lang:en-GB",
            "--epub-title-page=false", "--split-level=2", "--toc-depth=2",
            "--css=" + str(HERE / "reading.css"), "--output=" + str(epub),
        ], check=True)
        checker = Path(shutil.which("epubcheck") or "epubcheck").resolve()
        check_command = ["java", "-jar", str(checker)] if checker.suffix == ".jar" else [str(checker)]
        subprocess.run(check_command + [str(epub)], check=True)
        html = subprocess.check_output([
            "pandoc", str(output), "--from=markdown", "--to=html5",
        ], text=True)
        # Compare the entire body, including the HTML confession, in spine order.
        from html.parser import HTMLParser

        class Text(HTMLParser):
            def __init__(self):
                super().__init__()
                self.parts = []

            def handle_data(self, data):
                self.parts.append(data)

        def words(value):
            parser = Text()
            parser.feed(value)
            return " ".join("".join(parser.parts).split())

        with ZipFile(epub) as archive:
            container = ET.fromstring(archive.read("META-INF/container.xml"))
            package_path = next(e.attrib["full-path"] for e in container.iter() if e.tag.endswith("rootfile"))
            package = ET.fromstring(archive.read(package_path))
            ns = {"o": "http://www.idpf.org/2007/opf", "h": "http://www.w3.org/1999/xhtml"}
            items = {e.attrib["id"]: e.attrib for e in package.findall("o:manifest/o:item", ns)}
            bodies = []
            for ref in package.findall("o:spine/o:itemref", ns):
                item = items[ref.attrib["idref"]]
                if "nav" in item.get("properties", "").split():
                    continue
                page = ET.fromstring(archive.read(str(Path(package_path).parent / item["href"])))
                body = page.find("h:body", ns)
                bodies.append(ET.tostring(body, encoding="unicode", method="text"))
        assert " ".join(" ".join(bodies).split()) == words(html), "EPUB body differs from Markdown rendering"
        manifest["epub"] = {"file": epub.name, "sha256": digest(epub.read_bytes()), "validation": "EPUBCheck passed; full spine text equals rendered Markdown"}
    (HERE / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: manifest[k] for k in ("baseline_words_whitespace_including_markup", "frame_words_including_datelines", "reading_copy_words_whitespace_including_markup_and_markers", "chapter_count", "movement_count")}, indent=2))


if __name__ == "__main__":
    main()
