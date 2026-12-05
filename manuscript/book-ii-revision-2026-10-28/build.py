#!/usr/bin/env python3
"""Build the separate Agency revision, preserving the original edition's packaging."""
from pathlib import Path
from hashlib import sha256
import difflib, importlib.util, json, re, shutil, subprocess, sys, uuid
from zipfile import ZipFile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / 'final/book-ii-agency'
SOURCE_EPUB = ROOT / 'final/EMERGENCE-BOOK-II.epub'
STEM = 'EMERGENCE-BOOK-II-REVISION-2026-10-28'
NS = {'h': 'http://www.w3.org/1999/xhtml'}

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def word_count(s):
    return len(' '.join(line for line in s.splitlines()
                        if not line.startswith('#') and not re.fullmatch(r'\s*-{3,}\s*', line)).split())

def main():
    expected = json.loads((HERE / 'source-protection.json').read_text())
    changed_sources = [name for name, value in expected.items() if digest(ROOT / name) != value]
    assert not changed_sources, changed_sources
    structure = json.loads((HERE / 'structure.json').read_text())
    docs = structure['documents']
    assert len(docs) == 43
    assert sum(d['kind'] == 'chapter' for d in docs) == 40
    assert {d['file'] for d in docs} == {p.name for p in (HERE / 'chapters').glob('*.md')}
    assembled = '\n\n'.join((HERE / 'chapters' / d['file']).read_text().strip() for d in docs) + '\n'
    output = HERE / (STEM + '.md')
    output.write_text(assembled)
    assert not any(old in assembled for old in ['13:58', 'Who accepted the old assessment that morning',
        'who wanted the change that morning', 'current independent review that morning'])
    assert 'The package was already in use for both.' in assembled
    assert 'Malik could still suspend it.' in assembled
    assert 'nine seconds after settlement' in assembled
    assert 'eleven seconds' in assembled
    assert '2011' in assembled and '2037' in assembled
    for name in ['041-the-unfinished-run.md', '042-allowed-to-end.md']:
        assert (HERE/'chapters'/name).read_bytes() == (BASE/name).read_bytes()
    record = []
    diffs = []
    for d in docs:
        path = HERE / 'chapters' / d['file']
        old = (BASE / d['file']).read_text()
        new = path.read_text()
        assert re.findall(r'^#{1,3} .+$', old, re.M) == re.findall(r'^#{1,3} .+$', new, re.M)
        for left, right in [('“', '”')]:
            assert new.count(left) - new.count(right) == old.count(left) - old.count(right), d['file']
        record.append({**d, 'sha256': digest(path), 'baseline_markdown_sha256': digest(BASE/d['file']),
                       'baseline_words': word_count(old), 'words': word_count(new), 'changed': old != new})
        if old != new:
            diffs.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                fromfile='original/' + d['file'], tofile='revision/' + d['file']))
    (HERE / 'revision.diff').write_text(''.join(diffs))
    manifest = {'title': 'Agency', 'book': 'II', 'date': '2026-10-28',
        'status': 'Author-authorized separate revision; prose not yet accepted',
        'baseline': str(BASE.relative_to(ROOT)), 'chapter_count': 40,
        'source_documents': 43, 'protected_files_unchanged': len(expected),
        'word_count_method': 'Whitespace words excluding headings and horizontal rules; includes datelines; narrative chapters only',
        'baseline_narrative_words': sum(d['baseline_words'] for d in record if d['kind'] == 'chapter'),
        'narrative_words': sum(d['words'] for d in record if d['kind'] == 'chapter'),
        'reading_copy': output.name, 'reading_copy_sha256': digest(output), 'documents': record}
    if '--epub' in sys.argv:
        # Use the repository's original text/structure verifier for every chapter.
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location('extraction', ROOT / 'final/extract-chapters.py')
        extraction = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(extraction)
        replacements = {}
        with ZipFile(SOURCE_EPUB) as z:
            for d in record:
                source = z.read(d['source']).decode('utf-8')
                md = (HERE / 'chapters' / d['file']).read_text()
                if d['changed']:
                    body = subprocess.check_output(['pandoc', '-f', 'markdown-smart', '-t', 'html5',
                        '--section-divs', '--wrap=none'], input=md, text=True)
                    if d['file'] in ['039-the-interview.md', '040-the-open-position.md']:
                        body = body.replace('<p><em>', '<p class="dateline"><em>', 1)
                    revised, count = re.subn(r'(<body\b[^>]*>).*?(</body>)',
                        lambda m: m.group(1) + '\n' + body + m.group(2), source, flags=re.S)
                    assert count == 1
                    original_ids = {e.get('id') for e in ET.fromstring(source).iter() if e.get('id')}
                    revised_ids = {e.get('id') for e in ET.fromstring(revised).iter() if e.get('id')}
                    assert original_ids <= revised_ids, (d['file'], original_ids - revised_ids)
                    replacements[d['source']] = revised.encode()
                else:
                    revised = source
                extraction.verify(revised, md, d['file'])
            opf = z.read('EPUB/content.opf').decode()
            identifier = str(uuid.uuid5(uuid.NAMESPACE_URL, 'emergence-agency-2026-10-28-' + digest(output)))
            old_id = re.search(r'(<dc:identifier[^>]*>)(.*?)(</dc:identifier>)', opf).group(2)
            new_id = 'urn:uuid:' + identifier
            opf = opf.replace(old_id, new_id)
            opf = re.sub(r'(<dc:title[^>]*>).*?(</dc:title>)',
                lambda m: m.group(1) + 'Agency — revision 28 October 2026' + m.group(2), opf)
            opf = re.sub(r'(<dc:date[^>]*>).*?(</dc:date>)', r'\g<1>2026-10-28\g<2>', opf)
            opf = re.sub(r'(<meta property="dcterms:modified">).*?(</meta>)',
                r'\g<1>2026-10-28T12:00:00Z\g<2>', opf)
            opf = re.sub(r'<dc:description>.*?</dc:description>',
                '<dc:description>Book II of the Emergence Trilogy. Separate draft revision, 28 October 2026: memoir continuity and two aftermath chapters.</dc:description>', opf, flags=re.S)
            replacements['EPUB/content.opf'] = opf.encode()
            if 'EPUB/toc.ncx' in z.namelist():
                replacements['EPUB/toc.ncx'] = z.read('EPUB/toc.ncx').decode().replace(old_id, new_id).encode()
            epub_path = HERE / (STEM + '.epub')
            with ZipFile(epub_path, 'w') as target:
                for item in z.infolist():
                    target.writestr(item, replacements.get(item.filename, z.read(item.filename)))
        with ZipFile(epub_path) as revised, ZipFile(SOURCE_EPUB) as source:
            assert revised.namelist() == source.namelist()
            assert all(revised.read(n) == source.read(n) for n in source.namelist() if n not in replacements)
            for d in record:
                extraction.verify(revised.read(d['source']).decode(),
                    (HERE/'chapters'/d['file']).read_text(), d['file'])
        checker = Path(shutil.which('epubcheck') or 'epubcheck').resolve()
        command = ['java', '-jar', str(checker)] if checker.suffix == '.jar' else [str(checker)]
        subprocess.run(command + [str(epub_path)], check=True)
        manifest['epub'] = {'file': epub_path.name, 'sha256': digest(epub_path),
            'validation': 'EPUBCheck passed; all 43 document texts and structures match editable Markdown; unchanged EPUB resources preserved'}
    (HERE/'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: manifest[k] for k in ['chapter_count','baseline_narrative_words',
        'narrative_words','protected_files_unchanged']}, indent=2))
    for d in record:
        if d['changed']: print(d['file'], d['baseline_words'], '->', d['words'])

if __name__ == '__main__':
    main()
