#!/usr/bin/env python3
"""Build this isolated trial from the accepted edition; preserve all source files."""
from pathlib import Path
import hashlib
import html
import importlib.util
import json
import re
import sys
import uuid
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRIAL = HERE.parent / 'book-i-storm-trial-2026-10-09'
SOURCE = HERE.parent / 'book-i-collapse'
BASE = HERE.parent / 'EMERGENCE-BOOK-I.epub'
spec = importlib.util.spec_from_file_location('comparison_helpers', HERE.parent / 'book-i-neighbourhood-trial-2026-10-04/build-combined.py')
helpers = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helpers)
NS, OPF, DC = helpers.NS, helpers.OPF, helpers.DC

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def check_protected():
    baseline = json.loads((HERE / 'protected-baseline.json').read_text())
    for path, expected in baseline.items():
        assert sha(ROOT / path) == expected, f'Protected file changed: {path}'
    return len(baseline)

def main():
    protected = check_protected()
    originals = json.loads((SOURCE / 'manifest.json').read_text())['documents']
    replacements = {'039-the-winter-hours.md': '01-the-winter-hours.md',
                    '040-at-the-school.md': '02-at-the-school.md'}
    additions = {
        '040-at-the-school.md': [('03-storm-communications.md', 'interstitial', 'Public assistance channels — January 2047')],
        '041-the-days-they-chose.md': [('04-the-rooms-below.md', 'chapter', 'The rooms below')],
        '044-movement-v.md': [('06-the-rooms-available.md', 'chapter', 'The rooms available')],
    }
    order = []
    for doc in originals:
        name = doc['file']
        path = TRIAL / replacements[name] if name in replacements else SOURCE / name
        order.append((path, doc['kind'], doc['title'], name))
        for filename, kind, title in additions.get(name, []):
            order.append((TRIAL / filename, kind, title, None))

    files, documents, markdowns, late, baseline_late = {}, [], [], [], []
    chapters = 0
    in_late = False
    title = 'Collapse — storm trial, one interstitial'
    for index, (path, kind, label, original_name) in enumerate(order):
        md = path.read_text().strip()
        if kind == 'chapter':
            chapters += 1
            label = re.sub(r'^# (?:\d+\. )?', '', md.splitlines()[0])
            label = f'{chapters}. {label}'
            md = re.sub(r'^# [^\n]+', '# ' + label, md, count=1)
        if kind == 'front matter':
            md += '\n\n*Storm trial — one interstitial. 9 October 2026. Draft for comparison.*'
        if original_name == '034-movement-iv.md':
            in_late = True
        href = f'doc-{index:03d}.xhtml'
        xhtml = helpers.page(label, helpers.render(md), 'chapter' if kind == 'chapter' else 'bodymatter')
        helpers.chapter_tools.verify(xhtml, md, label)
        files['EPUB/' + href] = xhtml.encode()
        markdowns.append(md)
        if in_late:
            late.append(md)
        documents.append({'source': str(path.relative_to(ROOT)), 'source_sha256': sha(path),
                          'accepted_source': original_name, 'kind': kind, 'title': label,
                          'href': href, 'words': len(md.split())})

    assert chapters == 45
    assert sum(d['kind'] == 'movement' for d in documents) == 5
    assert sum(d['kind'] == 'interstitial' for d in documents) == 1
    in_late = False
    for doc in originals:
        if doc['file'] == '034-movement-iv.md':
            in_late = True
        if in_late:
            baseline_late.append((SOURCE / doc['file']).read_text().strip())
    # Only the two authorized prose replacements may use a substitute source.
    for d in documents:
        name = d['accepted_source']
        if name and name not in replacements:
            assert ROOT / d['source'] == SOURCE / name
    for name in ['042-the-part-i-wrote.md', '045-room-for-the-bowl.md',
                 '046-the-long-way-back.md', '047-ten-minutes.md',
                 '048-at-home.md', '049-the-record.md']:
        d = next(d for d in documents if d['accepted_source'] == name)
        assert d['source_sha256'] == sha(SOURCE / name)

    uid = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'emergence-storm-one-interstitial:' + ''.join(d['source_sha256'] for d in documents)))
    with zipfile.ZipFile(BASE) as archive:
        files['EPUB/style.css'] = archive.read('EPUB/style.css')
        files['META-INF/container.xml'] = archive.read('META-INF/container.xml')
        package = ET.fromstring(archive.read('EPUB/content.opf'))
    metadata = package.find('opf:metadata', NS)
    metadata.find('dc:title', NS).text = title
    metadata.find('dc:identifier', NS).text = uid
    for meta in metadata.findall('opf:meta', NS):
        if meta.get('property') == 'dcterms:modified':
            meta.text = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    ET.SubElement(metadata, f'{{{DC}}}description').text = 'Author-authorized drafting hypothesis; not an accepted replacement. Short February version; service notice and family messages omitted.'
    source_hrefs = {d['file']: Path(d['source']).name for d in originals}
    remap = {source_hrefs[d['accepted_source']]: d['href'] for d in documents if d['accepted_source']}
    remap['nav.xhtml'] = 'nav.xhtml'
    for ref in package.findall('opf:guide/opf:reference', NS):
        old = ref.get('href')
        assert old in remap, old
        ref.set('href', remap[old])
    manifest = package.find('opf:manifest', NS)
    spine = package.find('opf:spine', NS)
    manifest.clear()
    spine.clear()
    spine.set('toc', 'ncx')
    for i, d in enumerate(documents):
        ET.SubElement(manifest, f'{{{OPF}}}item', {'id': f'd{i}', 'href': d['href'], 'media-type': 'application/xhtml+xml'})
        ET.SubElement(spine, f'{{{OPF}}}itemref', {'idref': f'd{i}'})
    for ident, href, mime in [('nav', 'nav.xhtml', 'application/xhtml+xml'), ('ncx', 'toc.ncx', 'application/x-dtbncx+xml'), ('css', 'style.css', 'text/css')]:
        attr = {'id': ident, 'href': href, 'media-type': mime}
        if ident == 'nav':
            attr['properties'] = 'nav'
        ET.SubElement(manifest, f'{{{OPF}}}item', attr)
    ET.SubElement(spine, f'{{{OPF}}}itemref', {'idref': 'nav', 'linear': 'no'})
    ET.register_namespace('', OPF)
    ET.register_namespace('dc', DC)
    files['EPUB/content.opf'] = ET.tostring(package, encoding='utf-8', xml_declaration=True)
    nav, ncx = [], []
    for i, d in enumerate(documents):
        if d['kind'] == 'front matter':
            continue
        label = html.escape(d['title'])
        nav.append(f'<li><a href="{d["href"]}">{label}</a></li>')
        ncx.append(f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{label}</text></navLabel><content src="{d["href"]}"/></navPoint>')
    files['EPUB/nav.xhtml'] = helpers.page('Contents', '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + ''.join(nav) + '</ol></nav>', 'contents').encode()
    files['EPUB/toc.ncx'] = (f'<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head><docTitle><text>{html.escape(title)}</text></docTitle><navMap>' + ''.join(ncx) + '</navMap></ncx>').encode()
    for name, content in files.items():
        if name.endswith(('.xml', '.opf', '.ncx', '.xhtml')):
            for node in ET.fromstring(content).iter():
                for key in ('href', 'src'):
                    value = node.get(key)
                    if value and not re.match(r'[a-z]+:', value) and not value.startswith('#'):
                        target = str(Path(name).parent / value.split('#')[0])
                        assert target in files, (name, value)
    out = HERE / 'COLLAPSE-STORM-ONE-INTERSTITIAL.epub'
    with zipfile.ZipFile(out, 'w') as archive:
        archive.writestr('mimetype', b'application/epub+zip', compress_type=zipfile.ZIP_STORED)
        for name, data in files.items():
            archive.writestr(name, data, compress_type=zipfile.ZIP_DEFLATED)
    full = '\n\n'.join(markdowns) + '\n'
    # Exact omission test: no surviving prose may change.
    previous = (TRIAL / 'BOOK-I-STORM-TRIAL.md').read_text()
    expected = previous
    for filename in ('05-service-notice.md', '07-family-messages.md'):
        fragment = (TRIAL / filename).read_text().strip() + '\n\n'
        assert expected.count(fragment) == 1, filename
        expected = expected.replace(fragment, '', 1)
    expected = expected.replace('Storm trial — 9 October 2026. Draft for comparison.',
                                'Storm trial — one interstitial. 9 October 2026. Draft for comparison.', 1)
    assert full == expected, 'Unexpected difference beyond the two omissions and trial label'
    (HERE / 'BOOK-I-STORM-ONE-INTERSTITIAL.md').write_text(full)
    (HERE / 'READING-COPY.md').write_text('\n\n'.join(late) + '\n')
    (HERE / 'BASELINE-MOVEMENTS-IV-V.md').write_text('\n\n'.join(baseline_late) + '\n')
    baseline_words = sum(len((SOURCE / d['file']).read_text().split()) for d in originals)
    # Exclude the trial label's added words from the literary comparison.
    label_words = len('Storm trial — one interstitial. 9 October 2026. Draft for comparison.'.split())
    report = {'status': 'drafting hypothesis, not integrated', 'chapters': chapters,
              'movements': 5, 'interstitials': 1,
              'accepted_words_including_headings': baseline_words,
              'trial_words_including_headings_and_label': len(full.split()),
              'net_narrative_change_including_headings': len(full.split()) - baseline_words - label_words,
              'protected_files_unchanged': protected, 'text_structure_and_links_verified': True,
              'exact_two_omissions_verified': True,
              'omitted_sources': ['05-service-notice.md', '07-family-messages.md'],
              'previous_trial_narrative_words': 91958,
              'baseline_late_words': sum(len(x.split()) for x in baseline_late),
              'trial_late_words': sum(len(x.split()) for x in late),
              'source_epub_sha256': sha(BASE), 'trial_epub_sha256': sha(out), 'documents': documents}
    check_protected()
    (HERE / 'comparison-manifest.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'documents'}, indent=2))

if __name__ == '__main__':
    main()
