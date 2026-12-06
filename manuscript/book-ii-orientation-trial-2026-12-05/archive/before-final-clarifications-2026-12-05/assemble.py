"""Assemble the Markdown-only orientation experiment; protect its frozen source."""
from pathlib import Path
from hashlib import sha256
import difflib
import json
import re

HERE = Path(__file__).resolve().parent
OLD_LABEL = '*Comparison trial — shorter Afterward, 5 December 2026*'
NEW_LABEL = '*Comparison trial — investigation orientation, 5 December 2026*'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def render_document(source, kind):
    parts = re.split(r'^(#+) (.+)$', source, flags=re.MULTILINE)
    assert not parts[0].strip() and len(parts) > 1
    result = []
    for level, heading, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        divider = kind == 'movement' or level == '##'
        rank = '#' if divider or kind == 'recap' else '##'
        body = re.sub(r'(?:^|\n)-{4,}\s*\Z', '', body.strip()).strip()
        body = re.sub(r'^-{4,}$', '<p class="scene-break">&#42; &#42; &#42;</p>',
                      body, flags=re.MULTILINE)
        result.append(f'{rank} {heading}\n\n{body}'.strip())
    return '\n\n'.join(result)


def assemble(folder, label, structure):
    sections = ['# Agency\n\nAuke van Slooten\n\nBook II of the Emergence Trilogy', label]
    for row in structure:
        if row['kind'] != 'front matter':
            sections.append(render_document((folder / row['file']).read_text(), row['kind']))
    sections.append((HERE / 'afterword.md').read_text().strip())
    return '\n\n'.join(sections) + '\n'


def main():
    manifest = json.loads((HERE / 'manifest.json').read_text())
    actual_baseline = {str(f.relative_to(HERE / 'baseline')): digest(f)
                       for f in (HERE / 'baseline').rglob('*') if f.is_file()}
    assert actual_baseline == manifest['baseline_hashes'], 'Frozen source changed'
    for name, expected in manifest['support_hashes'].items():
        assert digest(HERE / name) == expected, name
    structure = json.loads((HERE / 'structure.json').read_text())
    expected_names = {row['file'] for row in structure}
    assert {f.name for f in (HERE / 'chapters').glob('*.md')} == expected_names
    assert {f.name: digest(f) for f in (HERE / 'baseline/chapters').glob('*.md')} == manifest['source_hashes']
    assert digest(HERE / 'edits.json') == manifest['edits_sha256']
    ledger = json.loads((HERE / 'edits.json').read_text())
    assert sorted({entry['file'] for entry in ledger}) == manifest['scope']
    for name in manifest['scope']:
        expected = (HERE / 'baseline/chapters' / name).read_text()
        for entry in ledger:
            if entry['file'] == name:
                assert expected.count(entry['before']) == 1
                expected = expected.replace(entry['before'], entry['after'], 1)
        assert expected == (HERE / 'chapters' / name).read_text(), name
    changed = [row['file'] for row in structure
               if (HERE / 'chapters' / row['file']).read_bytes()
               != (HERE / 'baseline/chapters' / row['file']).read_bytes()]
    assert changed == manifest['scope'], changed
    for name in expected_names:
        old = (HERE / 'baseline/chapters' / name).read_text()
        new = (HERE / 'chapters' / name).read_text()
        assert re.findall(r'^#+ .+$', old, re.M) == re.findall(r'^#+ .+$', new, re.M), name
        if name in changed:
            assert old.split('\n\n')[1] == new.split('\n\n')[1], 'Dateline changed'
    baseline = assemble(HERE / 'baseline/chapters', OLD_LABEL, structure)
    assert baseline == (HERE / 'baseline/AGENCY-PREVIOUS-TRIAL.md').read_text()
    trial = assemble(HERE / 'chapters', NEW_LABEL, structure)
    recovered = trial.replace(NEW_LABEL, OLD_LABEL, 1)
    patches = []
    stats = {}
    for name in changed:
        old = (HERE / 'baseline/chapters' / name).read_text()
        new = (HERE / 'chapters' / name).read_text()
        rendered_new = render_document(new, 'chapter')
        assert recovered.count(rendered_new) == 1
        recovered = recovered.replace(rendered_new, render_document(old, 'chapter'), 1)
        patches.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                      fromfile='baseline/chapters/' + name, tofile='chapters/' + name))
        stats[name] = {'before': len(old.split()), 'after': len(new.split())}
    assert recovered == baseline, 'Material outside the seven chapters changed'
    narrative = [row for row in structure if row['kind'] == 'chapter']
    assert len(narrative) == 40
    excerpt_names = changed
    excerpt = '\n\n'.join(render_document((HERE / 'chapters' / name).read_text(),
               next(row['kind'] for row in structure if row['file'] == name))
               for name in excerpt_names) + '\n'
    (HERE / 'AGENCY-ORIENTATION-TRIAL.md').write_text(trial)
    (HERE / 'REVISED-CHAPTERS.md').write_text(excerpt)
    (HERE / 'revision.diff').write_text(''.join(patches))
    manifest['chapter_count'] = 40
    manifest['word_counts_including_headings_and_datelines'] = stats
    manifest['net_words_added'] = sum(v['after'] - v['before'] for v in stats.values())
    manifest['draft_source_hashes'] = {name: digest(HERE / 'chapters' / name) for name in sorted(expected_names)}
    manifest['reading_copy_sha256'] = digest(HERE / 'AGENCY-ORIENTATION-TRIAL.md')
    manifest['excerpt_sha256'] = digest(HERE / 'REVISED-CHAPTERS.md')
    manifest['diff_sha256'] = digest(HERE / 'revision.diff')
    manifest['validation'] = ('Frozen sources verified; exactly seven chapter sources change; '
        '40 narrative chapters and all headings/datelines retained; inverse replacement '
        'recovers the preceding complete Markdown byte for byte. No EPUB generated.')
    (HERE / 'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'counts': stats, 'net_added': manifest['net_words_added'],
                      'validation': manifest['validation']}, indent=2))


if __name__ == '__main__':
    main()
