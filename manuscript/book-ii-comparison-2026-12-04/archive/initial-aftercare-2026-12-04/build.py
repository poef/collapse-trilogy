"""Build the separate Agency comparison and verify its text before delivery."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import difflib
import json
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent


def assemble(folder, trial):
    sections = ['# Agency\n\nAuke van Slooten\n\nBook II of the Emergence Trilogy']
    if trial:
        sections.append('*Comparison trial — 4 December 2026*')
    dividers = set()
    for document in json.loads((HERE / 'structure.json').read_text()):
        if document['kind'] == 'front matter':
            continue
        source = (folder / document['file']).read_text().strip()
        parts = re.split(r'^(#+) (.+)$', source, flags=re.MULTILINE)
        assert not parts[0].strip() and len(parts) > 1, document['file']
        for level, heading, body in zip(parts[1::3], parts[2::3], parts[3::3]):
            divider = document['kind'] == 'movement' or level == '##'
            if divider:
                dividers.add(heading)
            rank = '#' if divider or document['kind'] == 'recap' else '##'
            body = re.sub(r'(?:^|\n)-{4,}\s*\Z', '', body.strip()).strip()
            body = re.sub(
                r'^-{4,}$',
                '<p class="scene-break">&#42; &#42; &#42;</p>',
                body, flags=re.MULTILINE,
            )
            sections.append(f'{rank} {heading}\n\n{body}'.strip())
    sections.append((HERE / 'afterword.md').read_text().strip())
    return '\n\n'.join(sections) + '\n', dividers


def signature(node):
    """Compare prose, paragraph boundaries, emphasis and list structure."""
    tag = node.tag.rsplit('}', 1)[-1]
    if tag in ('svg', 'image'):
        return
    if re.fullmatch('h[1-6]', tag):
        tag = 'heading'
    keep = tag not in ('body', 'section', 'div', 'span')
    if keep:
        yield ('start', tag)
    if node.text and node.text.strip():
        yield ('text', ' '.join(node.text.split()))
    for child in node:
        yield from signature(child)
        if child.tail and child.tail.strip():
            yield ('text', ' '.join(child.tail.split()))
    if keep:
        yield ('end', tag)


def reading_pages(path):
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        package = ET.fromstring(archive.read('EPUB/content.opf'))
        items = {e.get('id'): e for e in package.find('{*}manifest')}
        result = []
        for ref in package.find('{*}spine'):
            item = items[ref.get('idref')]
            assert 'nav' not in item.get('properties', '').split()
            page = ET.fromstring(archive.read('EPUB/' + item.get('href')))
            result.append(page.find('{*}body'))
        return result


def main():
    trial, dividers = assemble(HERE / 'chapters', True)
    baseline, _ = assemble(HERE / 'baseline', False)
    manifest = json.loads((HERE / 'manifest.json').read_text())
    with tempfile.TemporaryDirectory() as directory:
        temp = Path(directory)
        source = temp / 'agency.md'
        source.write_text(trial)
        raw = temp / 'raw.epub'
        metadata = {
            'title': 'Agency — comparison trial 2026-12-04',
            'author': 'Auke van Slooten', 'lang': 'en-GB',
            'date': '2026-12-04', 'identifier': manifest['trial_identifier'],
            'belongs-to-collection': 'Emergence', 'group-position': '2',
        }
        subprocess.run([
            'pandoc', str(source), '-f', 'markdown-smart', '-t', 'epub3',
            '--epub-title-page=false', '--split-level=2', '--toc-depth=2',
            '--epub-cover-image=' + str(HERE / 'cover.png'),
            '--css=' + str(HERE / 'reading.css'),
            *[f'--metadata={key}:{value}' for key, value in metadata.items()],
            '-o', str(raw),
        ], check=True)
        target = temp / 'AGENCY-TRIAL.epub'
        with ZipFile(raw) as original, ZipFile(target, 'w') as result:
            for entry in original.infolist():
                content = original.read(entry)
                if entry.filename.startswith('EPUB/text/') and entry.filename.endswith('.xhtml'):
                    page = content.decode()
                    if any(f'<h1>{name}</h1>' in page for name in dividers):
                        page = page.replace('class="level1"', 'class="level2"')
                        page = page.replace('<h1>', '<h2 style="font-size: 2em; margin: 0.67em 0;">')
                        content = page.replace('</h1>', '</h2>').encode()
                result.writestr(entry, content)
        checker = Path(shutil.which('epubcheck') or 'epubcheck').resolve()
        command = ['java', '-jar', str(checker)] if checker.suffix == '.jar' else [str(checker)]
        subprocess.run([*command, str(target)], check=True)
        html = subprocess.check_output(
            ['pandoc', '-f', 'markdown-smart', '-t', 'html4'],
            input=trial, text=True,
        )
        expected = list(signature(ET.fromstring('<body>' + html + '</body>')))
        pages = reading_pages(target)
        actual = [token for page in pages for token in signature(page)]
        assert expected == actual, 'EPUB differs from assembled trial source'
        original = reading_pages(HERE / 'baseline/AGENCY-BASELINE.epub')
        assert len(original) == len(pages)
        changed = []
        for i, (old, new) in enumerate(zip(original, pages)):
            if list(signature(old)) != list(signature(new)):
                changed.append(i)
        assert changed == [1, 4], changed  # Trial label and Aftercare.
        with ZipFile(target) as book:
            assert book.read('EPUB/styles/stylesheet1.css') == (HERE / 'reading.css').read_bytes()
            package = ET.fromstring(book.read('EPUB/content.opf'))
            cover = next(e for e in package.find('{*}manifest') if 'cover-image' in e.get('properties', '').split())
            assert book.read('EPUB/' + cover.get('href')) == (HERE / 'cover.png').read_bytes()
        shutil.copyfile(target, HERE / target.name)
    (HERE / 'AGENCY-TRIAL.md').write_text(trial)
    (HERE / 'baseline/AGENCY-BASELINE.md').write_text(baseline)
    patches = []
    for path in sorted((HERE / 'chapters').glob('*.md')):
        old = (HERE / 'baseline' / path.name).read_text()
        new = path.read_text()
        patches.extend(difflib.unified_diff(
            old.splitlines(keepends=True), new.splitlines(keepends=True),
            fromfile='baseline/' + path.name, tofile='chapters/' + path.name,
        ))
    (HERE / 'revision.diff').write_text(''.join(patches))
    manifest['trial_sha256'] = sha256((HERE / 'AGENCY-TRIAL.epub').read_bytes()).hexdigest()
    manifest['validation'] = (
        'EPUBCheck passed. Complete reading-order text and inline structure '
        'match the trial Markdown. Baseline comparison locates differences '
        'only in the trial title label and Aftercare. Cover and stylesheet match.'
    )
    (HERE / 'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(manifest['validation'])


if __name__ == '__main__':
    main()
