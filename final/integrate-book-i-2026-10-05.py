#!/usr/bin/env python3
"""One-time, exact promotion of the author-approved Book I omission edition."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import xml.etree.ElementTree as ET
import zipfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TRIAL = HERE / 'book-i-neighbourhood-trial-2026-10-04'
ACTIVE = HERE / 'book-i-collapse'
EPUB = HERE / 'EMERGENCE-BOOK-I.epub'
ARCHIVE = HERE / 'archive/book-i-before-acceptance-2026-10-05'
NS = {'h': 'http://www.w3.org/1999/xhtml', 'opf': 'http://www.idpf.org/2007/opf',
      'dc': 'http://purl.org/dc/elements/1.1/'}
spec = importlib.util.spec_from_file_location('chapter_tools', HERE / 'extract-chapters.py')
chapter_tools = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chapter_tools)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert not ARCHIVE.exists(), 'Already integrated, or archive exists; refusing to overwrite it.'
    accepted = TRIAL / 'COLLAPSE-WITHOUT-THURSDAY-ROOM.epub'
    report = json.loads((TRIAL / 'without-thursday-room-manifest.json').read_text())
    assert sha(accepted) == report['epub_sha256']
    baseline = json.loads((TRIAL / 'comparison-manifest.json').read_text())
    for item in baseline['protected_files']:
        assert sha(ROOT / item['path']) == item['sha256'], item['path']
    preserved = {p: sha(p) for p in TRIAL.rglob('*')
                 if p.is_file() and p.name not in ('README.md', 'build-combined.py')}
    other_books = {ROOT / d['path']: d['sha256'] for d in baseline['protected_files']
                   if not d['path'].startswith('final/book-i-collapse/')
                   and d['path'] != 'final/EMERGENCE-BOOK-I.epub'}
    original_files = {p.relative_to(ACTIVE): sha(p) for p in ACTIVE.rglob('*') if p.is_file()}
    original_epub_hash = sha(EPUB)
    with zipfile.ZipFile(accepted) as z:
        entries = {i.filename: (i, z.read(i.filename)) for i in z.infolist()}
    title_path = 'EPUB/title.xhtml'
    title = entries[title_path][1].decode()
    label = '<p class="subtitle">Comparison trial: without The Thursday room<br/>4 October 2026</p>'
    assert title.count(label) == 1
    entries[title_path] = (entries[title_path][0], title.replace(label, '').encode())
    package = ET.fromstring(entries['EPUB/content.opf'][1])
    metadata = package.find('opf:metadata', NS)
    metadata.find('dc:title', NS).text = 'Collapse'
    metadata.find('dc:date', NS).text = '2026-10-05'
    uid = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'emergence-book-i-approved:' + sha(accepted)))
    metadata.find('dc:identifier', NS).text = uid
    description = metadata.find('dc:description', NS)
    assert description.text == 'Provisional full Book I comparison edition. Not an approved replacement.'
    metadata.remove(description)
    for meta in metadata.findall('opf:meta', NS):
        if meta.get('property') == 'dcterms:modified':
            meta.text = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    ET.register_namespace('', NS['opf'])
    ET.register_namespace('dc', NS['dc'])
    entries['EPUB/content.opf'] = (entries['EPUB/content.opf'][0], ET.tostring(package, encoding='utf-8', xml_declaration=True))
    ncx = ET.fromstring(entries['EPUB/toc.ncx'][1])
    n = {'n': 'http://www.daisy.org/z3986/2005/ncx/'}
    ncx.find('n:docTitle/n:text', n).text = 'Collapse'
    for meta in ncx.findall('n:head/n:meta', n):
        if meta.get('name') == 'dtb:uid':
            meta.set('content', uid)
    ET.register_namespace('', n['n'])
    entries['EPUB/toc.ncx'] = (entries['EPUB/toc.ncx'][0], ET.tostring(ncx, encoding='utf-8', xml_declaration=True))

    with tempfile.TemporaryDirectory(prefix='book-i-acceptance-') as tmp:
        stage = Path(tmp)
        staged_epub = stage / EPUB.name
        with zipfile.ZipFile(staged_epub, 'w') as z:
            for info, data in entries.values():
                z.writestr(info, data)
        folder = stage / ACTIVE.name
        folder.mkdir()
        docs, texts, mapping = [], [], []
        for i, d in enumerate(report['documents']):
            source = ROOT / d['source']
            assert sha(source) == d['sha256'], source
            md = source.read_text().strip()
            if d['kind'] == 'chapter':
                md = re.sub(r'^# [^\n]+', '# ' + d['title'], md, count=1)
            md += '\n'
            href = 'EPUB/' + d['href']
            xhtml = entries[href][1].decode()
            chapter_tools.verify(xhtml, md, d['title'])
            filename = f"{i:03d}-{chapter_tools.slug(d['title'])}.md"
            (folder / filename).write_text(md)
            texts.append(md.strip())
            headings = [''.join(x.itertext()) for x in ET.fromstring(xhtml).iter()
                        if x.tag.rsplit('}', 1)[-1] in ('h1', 'h2', 'h3')]
            docs.append({'file': filename, 'kind': d['kind'], 'title': d['title'],
                         'headings': headings, 'source': href, 'spine_position': i + 1,
                         'linear': 'yes', 'source_sha256': hashlib.sha256(entries[href][1]).hexdigest()})
            mapping.append({'file': filename, 'accepted_source': d['source'], 'sha256': sha(folder / filename)})
        assert '\n\n'.join(texts) + '\n' == (TRIAL / 'BOOK-I-WITHOUT-THURSDAY-ROOM.md').read_text()
        manifest = {'book': 'I', 'title': 'Collapse', 'series': 'Emergence',
                    'source_epub': '../' + EPUB.name, 'source_sha256': sha(staged_epub),
                    'extracted': '2026-10-05', 'markdown_format': chapter_tools.MARKDOWN,
                    'documents': docs, 'excluded': [{'source': 'EPUB/nav.xhtml', 'reason': 'generated table of contents'}]}
        (folder / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
        readme = ['# Book I — Collapse', '',
                  'Author-approved version integrated on 5 October 2026.', '',
                  '43 narrative chapters in five movements, 86,902 words including headings.',
                  'Edit the numbered Markdown files here; `manifest.json` gives the reading order.',
                  'Filename prefixes count all documents, not only narrative chapters.', '',
                  'The matching [official EPUB](../EMERGENCE-BOOK-I.epub) contains the accepted',
                  'neighbourhood and Sidetone rewrite without “The Thursday room.” No additional',
                  'prose changes were made during integration. Later edits require a new build.', '',
                  'The prior chapter folder and EPUB are preserved in',
                  '`../archive/book-i-before-acceptance-2026-10-05/`. Trial editions remain in',
                  '`../book-i-neighbourhood-trial-2026-10-04/`. See the',
                  '[acceptance record](../../planning/BOOK-I-ACCEPTANCE-2026-10-05.md).', '',
                  'Text and structure are verified against the accepted edition. Covers and',
                  'final typography remain deferred. No earlier Recall scene has been added.', '',
                  '## Reading order', '']
        readme += [f"- [{d['file']}]({d['file']}) — {d['kind']}" for d in docs]
        (folder / 'README.md').write_text('\n'.join(readme) + '\n')
        subprocess.run(['java', '-jar', '/usr/share/java/epubcheck.jar', str(staged_epub)], check=True)
        ARCHIVE.mkdir(parents=True)
        shutil.copy2(EPUB, ARCHIVE / EPUB.name)
        shutil.move(str(ACTIVE), str(ARCHIVE / ACTIVE.name))
        shutil.move(str(folder), str(ACTIVE))
        shutil.copy2(staged_epub, EPUB)

    for relative, digest in original_files.items():
        assert sha(ARCHIVE / ACTIVE.name / relative) == digest
    assert sha(ARCHIVE / EPUB.name) == original_epub_hash
    for path, digest in {**preserved, **other_books}.items():
        assert sha(path) == digest, path
    audit = {'accepted': '2026-10-05', 'chapters': 43, 'words_including_headings': 86902,
             'accepted_epub_sha256': sha(accepted), 'official_epub_sha256': sha(EPUB),
             'archived_epub_sha256': original_epub_hash, 'archive': str(ARCHIVE.relative_to(ROOT)),
             'trial_artifacts_preserved': len(preserved), 'other_book_files_preserved': len(other_books),
             'exact_accepted_markdown_match': True, 'text_and_structure_verified': True,
             'epubcheck': 'zero errors and warnings', 'documents': mapping}
    (ARCHIVE / 'integration-manifest.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: v for k, v in audit.items() if k != 'documents'}, indent=2))


if __name__ == '__main__':
    main()
