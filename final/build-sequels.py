"""Rebuild Agency and Chrysalis from the ordered editing sources."""
from pathlib import Path
import json
from hashlib import sha256
import re
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

FINAL = Path(__file__).resolve().parent
REFERENCE = FINAL / 'book-i-collapse-memoir'
BOOKS = [
    ('II', 2, 'Agency', '5ecbac50-8f74-4ff8-bcde-bef588e499ad', '2026-12-08'),
    ('III', 3, 'Chrysalis', 'd986da82-1b8a-451d-bedc-c2bb353ad747', '2026-12-08'),
]


def assemble(folder, roman, title):
    manifest = json.loads((folder / 'manifest.json').read_text())
    sections = [f'# {title}\n\nAuke van Slooten\n\nBook {roman} of the Emergence Trilogy']
    sections.append((FINAL / 'license.md').read_text().strip())
    dividers = set()
    for document in manifest['documents']:
        if document['kind'] == 'front matter':
            continue  # Both books use one title page with the full author credit.
        source = (folder / document['file']).read_text().strip()
        parts = re.split(r'^(#+) (.+)$', source, flags=re.MULTILINE)
        if parts[0].strip() or len(parts) == 1:
            raise ValueError(f"Expected an opening heading in {document['file']}")
        for level, heading, body in zip(parts[1::3], parts[2::3], parts[3::3]):
            divider = document['kind'] == 'movement' or (roman == 'II' and level == '##')
            if divider:
                dividers.add(heading)
            rank = '#' if divider or document['kind'] == 'recap' else '##'
            # Page boundaries replace the old trailing rules. Interior rules
            # use the same scene-break ornament as Collapse.
            body = re.sub(r'(?:^|\n)-{4,}\s*\Z', '', body.strip()).strip()
            body = re.sub(r'^-{4,}$', '<p class="scene-break">&#42; &#42; &#42;</p>',
                          body, flags=re.MULTILINE)
            sections.append(f'{rank} {heading}\n\n{body}'.strip())
    sections.append((REFERENCE / 'afterword.md').read_text().strip())
    return '\n\n'.join(sections) + '\n', dividers


def build(roman, number, title, identifier, pub_date, temp):
    folder = FINAL / f'book-{roman.lower()}-{title.lower()}'
    text, dividers = assemble(folder, roman, title)
    manuscript = temp / f'{title}.md'
    manuscript.write_text(text)
    cover = FINAL.parent / 'cover-art' / f'EMERGENCE-BOOK-{roman}-{title.upper()}-COVER-2026-12-04.png'
    metadata = {'title': title, 'author': 'Auke van Slooten', 'lang': 'en-GB',
                'date': pub_date, 'identifier': 'urn:uuid:' + identifier,
                'belongs-to-collection': 'Emergence', 'group-position': str(number)}
    metadata['rights'] = ' '.join((FINAL / 'license.md').read_text().split('\n\n', 1)[1].split()).replace('<', '').replace('>', '')
    raw = temp / (title + '.epub')
    subprocess.run(['pandoc', str(manuscript), '-f', 'markdown-smart', '-t', 'epub3',
                    '--epub-title-page=false', '--split-level=2', '--toc-depth=2',
                    '--epub-cover-image=' + str(cover), '--css=' + str(REFERENCE / 'reading.css'),
                    *[f'--metadata={key}:{value}' for key, value in metadata.items()],
                    '-o', str(raw)], check=True)
    target = temp / f'EMERGENCE-BOOK-{roman}.epub'
    with ZipFile(raw) as source, ZipFile(target, 'w') as result:
        for entry in source.infolist():
            content = source.read(entry)
            # Build the navigation tree with chapters inside movements, then
            # retain the six approved level-two divider headings in Agency.
            if roman == 'II' and entry.filename.startswith('EPUB/text/') and entry.filename.endswith('.xhtml'):
                page = content.decode()
                if any(f'<h1>{name}</h1>' in page for name in dividers):
                    page = page.replace('class="level1"', 'class="level2"')
                    page = page.replace('<h1>', '<h2 style="font-size: 2em; margin: 0.67em 0;">')
                    content = page.replace('</h1>', '</h2>').encode()
            result.writestr(entry, content)
    checker = Path(shutil.which('epubcheck') or 'epubcheck').resolve()
    command = ['java', '-jar', str(checker)] if checker.suffix == '.jar' else [str(checker)]
    subprocess.run([*command, str(target)], check=True)
    return target, manuscript, folder


if __name__ == '__main__':
    selected = BOOKS
    if '--book' in sys.argv:
        wanted = sys.argv[sys.argv.index('--book') + 1].upper()
        selected = [b for b in BOOKS if b[0] == wanted]
        assert selected, f'Unknown book: {wanted}'
    with tempfile.TemporaryDirectory(dir=FINAL) as folder:
        editions = [build(*book, Path(folder)) for book in selected]
        for edition, manuscript, source_folder in editions:
            shutil.copyfile(manuscript, source_folder / (edition.stem + '.md'))
            if (FINAL / (edition.stem + '.md')).exists():
                shutil.copyfile(manuscript, FINAL / (edition.stem + '.md'))
            manifest_path = source_folder / 'manifest.json'
            manifest = json.loads(manifest_path.read_text())
            for doc in manifest['documents']:
                doc['current_markdown_sha256'] = sha256((source_folder / doc['file']).read_bytes()).hexdigest()
            manifest['current_edition'].update({
                'reading_copy_sha256': sha256(manuscript.read_bytes()).hexdigest(),
                'epub_sha256': sha256(edition.read_bytes()).hexdigest(),
                'license': 'CC BY 4.0',
                'license_url': 'https://creativecommons.org/licenses/by/4.0/',
                'license_scope': 'Text and cover artwork',
                'license_notice_sha256': sha256((FINAL / 'license.md').read_bytes()).hexdigest(),
            })
            manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
            edition.replace(FINAL / edition.name)
