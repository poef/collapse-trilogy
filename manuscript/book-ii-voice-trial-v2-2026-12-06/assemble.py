"""Apply the selective Recall-aware voice v2 edit ledger, assemble Markdown, and verify all invariants."""
from pathlib import Path
from hashlib import sha256
import difflib
import json
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OFFICIAL = ROOT / 'final' / 'book-ii-agency'
TRIAL_LABEL = '*Comparison trial v2 — selective Recall-aware voice pass, 6 December 2026*'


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


def assemble(folder, structure, label=None):
    sections = ['# Agency\n\nAuke van Slooten\n\nBook II of the Emergence Trilogy']
    if label:
        sections.append(label)
    sections.append((HERE / 'license.md').read_text().strip())
    for row in structure:
        if row['kind'] != 'front matter':
            sections.append(render_document((folder / row['file']).read_text(), row['kind']))
    sections.append((HERE / 'afterword.md').read_text().strip())
    return '\n\n'.join(sections) + '\n'


def build_changes_md(ledger):
    lines = [
        '# Agency Recall-aware voice pass v2 — exact before/after changes',
        '',
        '6 December 2026. Selective Markdown comparison trial built from the current official `final/book-ii-agency/` edition (post–clarity-v2 integration), incorporating all review refinements and author decisions on Trial v1. Official sources and EPUBs remain unchanged.',
        '',
        'What v2 restores from the official edition relative to Trial v1:',
        '- *Correct* (`005`): Pieter’s original ambiguous pause restored in full.',
        '- *The Protected Man* (`012`): *“Say the uglier thing”* and the *“Beside. / Not under. / Good.”* ritual restored; duplicate paper-folding removed and an observable cue added.',
        '- *Maud’s Table* (`014`): Maud’s greeting (*“Terrible manners. Correct instinct.”*), *“philosophy with crackers,”* *“Be available and underqualified,”* and Pieter’s original pear exchange restored.',
        '- *Bad With Context* (`024`): *“I warned the sentence”* merged into Ruben’s bluntness, and *“a long time”* used instead of *“thirty years.”*',
        '- *Aftercare* (`002`): fixed panel-opening sequence (*“what Samira was staring at”*).',
        '- *What Her Father Knew* (`022`): kept Anouk’s earned *“Elias”* while refining *“clever”* to *“whether they could do the work.”*',
        '',
    ]
    current_chapter = None
    for idx, entry in enumerate(ledger, 1):
        if entry['chapter'] != current_chapter:
            current_chapter = entry['chapter']
            lines.append(f"## {current_chapter} (`{entry['file']}`)")
            lines.append('')
        lines.append(f"### Edit {idx} [{entry['category']}] — {entry['purpose']}")
        lines.append('')
        lines.append('**Before**')
        lines.append('')
        for para in entry['before'].split('\n\n'):
            lines.append('> ' + para)
            lines.append('>')
        lines.pop()
        lines.append('')
        lines.append('**After**')
        lines.append('')
        for para in entry['after'].split('\n\n'):
            lines.append('> ' + para)
            lines.append('>')
        lines.pop()
        lines.append('')
    return '\n'.join(lines).rstrip() + '\n'


def main():
    structure = json.loads((HERE / 'structure.json').read_text())
    ledger = json.loads((HERE / 'edits.json').read_text())
    expected_names = {row['file'] for row in structure}

    for name in sorted(expected_names):
        assert digest(HERE / 'baseline/chapters' / name) == digest(OFFICIAL / name), f'Baseline drift: {name}'
    assert digest(HERE / 'baseline/AGENCY-BASELINE.md') == digest(OFFICIAL / 'EMERGENCE-BOOK-II.md')
    assert digest(HERE / 'license.md') == digest(ROOT / 'final/license.md')
    assert digest(HERE / 'afterword.md') == digest(ROOT / 'final/book-i-collapse-memoir/afterword.md')

    scoped = sorted({entry['file'] for entry in ledger})
    for name in sorted(expected_names):
        text = (HERE / 'baseline/chapters' / name).read_text()
        if name in scoped:
            for entry in ledger:
                if entry['file'] == name:
                    count = text.count(entry['before'])
                    assert count == 1, f"Expected 1 match in {name}, found {count}: {entry['before'][:60]!r}"
                    text = text.replace(entry['before'], entry['after'], 1)
        (HERE / 'chapters' / name).write_text(text)

    changed = [row['file'] for row in structure
               if (HERE / 'chapters' / row['file']).read_bytes()
               != (HERE / 'baseline/chapters' / row['file']).read_bytes()]
    assert sorted(changed) == scoped, (changed, scoped)
    for name in sorted(expected_names):
        old = (HERE / 'baseline/chapters' / name).read_text()
        new = (HERE / 'chapters' / name).read_text()
        assert re.findall(r'^#+ .+$', old, re.M) == re.findall(r'^#+ .+$', new, re.M), f'Heading changed in {name}'

    baseline_md = assemble(HERE / 'baseline/chapters', structure, label=None)
    assert baseline_md == (HERE / 'baseline/AGENCY-BASELINE.md').read_text(), 'Baseline assembly mismatch'

    trial_md = assemble(HERE / 'chapters', structure, label=TRIAL_LABEL)
    recovered = trial_md.replace(TRIAL_LABEL + '\n\n', '', 1)
    patches = []
    stats = {}
    for name in changed:
        old = (HERE / 'baseline/chapters' / name).read_text()
        new = (HERE / 'chapters' / name).read_text()
        rendered_new = render_document(new, 'chapter')
        assert recovered.count(rendered_new) == 1, f'Could not locate rendered chapter {name}'
        recovered = recovered.replace(rendered_new, render_document(old, 'chapter'), 1)
        patches.extend(difflib.unified_diff(
            old.splitlines(True), new.splitlines(True),
            fromfile='baseline/chapters/' + name, tofile='chapters/' + name))
        stats[name] = {'before': len(old.split()), 'after': len(new.split()), 'delta': len(new.split()) - len(old.split())}

    assert recovered == baseline_md, 'Inverse recovery failed'

    narrative = [row for row in structure if row['kind'] == 'chapter']
    assert len(narrative) == 40

    excerpt_md = '\n\n'.join(
        render_document((HERE / 'chapters' / name).read_text(), 'chapter')
        for name in changed
    ) + '\n'

    (HERE / 'AGENCY-VOICE-TRIAL-V2.md').write_text(trial_md)
    (HERE / 'REVISED-CHAPTERS.md').write_text(excerpt_md)
    (HERE / 'CHANGES.md').write_text(build_changes_md(ledger))
    (HERE / 'revision.diff').write_text(''.join(patches))

    manifest = {
        'status': 'Separate Markdown comparison trial v2 — awaiting author judgment (not promoted to final/ or EPUB)',
        'date': '2026-12-06',
        'baseline_source': 'final/book-ii-agency/',
        'baseline_reading_copy_sha256': digest(HERE / 'baseline/AGENCY-BASELINE.md'),
        'preceding_trial': 'manuscript/book-ii-voice-trial-2026-12-06/',
        'scope': changed,
        'changed_chapter_count': len(changed),
        'edit_count': len(ledger),
        'chapter_count': len(narrative),
        'word_counts_including_headings': stats,
        'net_words_added': sum(v['delta'] for v in stats.values()),
        'edits_sha256': digest(HERE / 'edits.json'),
        'reading_copy': 'AGENCY-VOICE-TRIAL-V2.md',
        'reading_copy_sha256': digest(HERE / 'AGENCY-VOICE-TRIAL-V2.md'),
        'excerpt': 'REVISED-CHAPTERS.md',
        'excerpt_sha256': digest(HERE / 'REVISED-CHAPTERS.md'),
        'changes_sha256': digest(HERE / 'CHANGES.md'),
        'diff_sha256': digest(HERE / 'revision.diff'),
        'baseline_chapter_hashes': {name: digest(HERE / 'baseline/chapters' / name) for name in sorted(expected_names)},
        'trial_chapter_hashes': {name: digest(HERE / 'chapters' / name) for name in sorted(expected_names)},
        'validation': (
            f'Frozen baseline matches current final/book-ii-agency/ byte for byte; '
            f'all {len(ledger)} edits replay cleanly across exactly {len(changed)} chapter files; '
            f'{40 - len(changed)} narrative chapters, front matter, recap, movement dividers, license and Afterword remain byte-identical; '
            f'40 narrative chapters and all headings retained; '
            f'inverse replacement recovers official EMERGENCE-BOOK-II.md byte for byte. No EPUB generated.'
        ),
    }
    (HERE / 'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({
        'changed_chapters': len(changed),
        'edits': len(ledger),
        'net_words_added': manifest['net_words_added'],
        'stats': stats,
        'validation': manifest['validation'],
    }, indent=2))


if __name__ == '__main__':
    main()
