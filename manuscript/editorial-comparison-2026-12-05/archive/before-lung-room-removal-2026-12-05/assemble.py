"""Assemble the bounded editorial comparison without touching official editions."""
from pathlib import Path
import difflib
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def assemble_collapse(root):
    book = root / 'book-i'
    order = json.loads((book / 'structure.json').read_text())
    assert len(order) == 44
    sections = [(book / 'opening.md').read_text().strip()]
    for number, roman in enumerate(['I', 'II', 'III', 'IV', 'V'], 1):
        sections.append('# Movement ' + roman)
        if number == 1:
            sections.append((book / 'confession.md').read_text().strip())
        frame = book / 'frames' / f'{number:02d}-movement-{roman.lower()}.md'
        sections.extend([frame.read_text().strip(), '<div class="page-break"></div>'])
        for chapter in order:
            if chapter['movement'] == number:
                sections.append((book / chapter['file']).read_text().strip())
    sections.append((book / 'afterword.md').read_text().strip())
    return '\n\n'.join(sections) + '\n'


def assemble_chrysalis(root):
    book = root / 'book-iii'
    order = json.loads((book / 'manifest.json').read_text())['documents']
    assert sum(d['kind'] == 'chapter' for d in order) == 17
    sections = ['# Chrysalis\n\nAuke van Slooten\n\nBook III of the Emergence Trilogy']
    for document in order:
        if document['kind'] == 'front matter':
            continue
        source = (book / 'chapters' / document['file']).read_text().strip()
        parts = re.split(r'^(#+) (.+)$', source, flags=re.MULTILINE)
        assert not parts[0].strip() and len(parts) > 1
        for heading, body in zip(parts[2::3], parts[3::3]):
            rank = '#' if document['kind'] in ['movement', 'recap'] else '##'
            body = re.sub(r'(?:^|\n)-{4,}\s*\Z', '', body.strip()).strip()
            body = re.sub(r'^-{4,}$', '<p class="scene-break">&#42; &#42; &#42;</p>',
                          body, flags=re.MULTILINE)
            sections.append(f'{rank} {heading}\n\n{body}'.strip())
    sections.append((root / 'book-i/afterword.md').read_text().strip())
    return '\n\n'.join(sections) + '\n'


def main():
    manifest = json.loads((HERE / 'manifest.json').read_text())
    for relative, expected in manifest['baseline_file_hashes'].items():
        assert digest(HERE / relative) == expected, relative

    # Verify every source against the preserved baseline and the explicit edit ledger.
    baseline = HERE / 'baseline'
    changed = []
    for book in ['book-i', 'book-iii']:
        for original in sorted((baseline / book).rglob('*')):
            if not original.is_file():
                continue
            relative = str(original.relative_to(baseline))
            expected = original.read_text()
            for edit in manifest['edits']:
                if edit['file'] == relative:
                    assert expected.count(edit['before']) == 1, relative
                    expected = expected.replace(edit['before'], edit['after'])
            actual = (HERE / relative).read_text()
            assert actual == expected, 'Unrecorded source change: ' + relative
            if actual != original.read_text():
                changed.append(relative)

    assert set(changed) == {edit['file'] for edit in manifest['edits']}
    differences = []
    results = {}
    for name, assemble in [('COLLAPSE', assemble_collapse), ('CHRYSALIS', assemble_chrysalis)]:
        original = (baseline / f'{name}-BASELINE.md').read_text()
        assert assemble(baseline) == original, name + ' baseline assembly changed'
        revised = assemble(HERE)
        assert re.findall(r'^#+ .+$', original, re.M) == re.findall(r'^#+ .+$', revised, re.M)
        target = HERE / f'{name}-EDITORIAL-TRIAL.md'
        target.write_text(revised)
        differences.extend(difflib.unified_diff(
            original.splitlines(True), revised.splitlines(True),
            fromfile=f'baseline/{name}-BASELINE.md', tofile=target.name))
        results[name] = {
            'file': target.name,
            'sha256': digest(target),
            'word_delta': len(revised.split()) - len(original.split()),
        }
    (HERE / 'revision.diff').write_text(''.join(differences))
    manifest['changed_chapters'] = changed
    manifest['reading_copies'] = results
    manifest['validation'] = (
        'Frozen baseline hashes; exact edit replay for every source; identical heading '
        'order; baseline assembly equals official-source assembly; no EPUB generation.'
    )
    (HERE / 'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'changed_chapters': len(changed), 'reading_copies': results}, indent=2))


if __name__ == '__main__':
    main()
