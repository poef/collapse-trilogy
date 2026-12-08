"""Build accepted memoir Book I; validate before publishing its official EPUB."""
from pathlib import Path
from hashlib import sha256
import json,re,shutil,subprocess,sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile
from html.parser import HTMLParser
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
ROMANS=['I','II','III','IV','V']
def digest(p):return sha256(p.read_bytes()).hexdigest()
def words(s):
    lines=[]
    for line in s.splitlines():
        if line.startswith(('#','```','<div','</div','<p class=')) or line.strip() in ['\\* \\* \\*','* * *','---']:continue
        line=re.sub(r'</?(?:p|em|strong)>','',line)
        lines.append(line)
    return len(' '.join(lines).split())
def check_sources():
    expected=json.loads((HERE/'source-protection.json').read_text())
    changed=[f for f,h in expected.items() if digest(ROOT/f)!=h]
    assert not changed,changed
    return len(expected)
def epub(output):
    target=output.with_suffix('.epub')
    rights=' '.join((ROOT/'final/license.md').read_text().split('\n\n',1)[1].split()).replace('<','').replace('>','')
    cover=ROOT/'cover-art/EMERGENCE-BOOK-I-COLLAPSE-COVER-2026-12-04.png'
    subprocess.run(['pandoc',str(output),'--from=markdown','--to=epub3','--metadata=title:Collapse','--metadata=author:Auke van Slooten','--metadata=lang:en-GB','--metadata=date:2026-12-07','--metadata=belongs-to-collection:Emergence','--metadata=group-position:1','--metadata=rights:'+rights,'--epub-cover-image='+str(cover),'--epub-title-page=false','--split-level=2','--toc-depth=2','--css='+str(HERE/'reading.css'),'--output='+str(target)],check=True)
    checker=Path(shutil.which('epubcheck') or 'epubcheck').resolve()
    cmd=['java','-jar',str(checker)] if checker.suffix=='.jar' else [str(checker)]
    subprocess.run(cmd+[str(target)],check=True)
    html=subprocess.check_output(['pandoc',str(output),'--from=markdown','--to=html5'],text=True)
    class Text(HTMLParser):
        def __init__(self):super().__init__();self.parts=[]
        def handle_data(self,data):self.parts.append(data)
    parser=Text();parser.feed(html);expected=' '.join(''.join(parser.parts).split())
    with ZipFile(target) as z:
        container=ET.fromstring(z.read('META-INF/container.xml'))
        package_path=next(x.attrib['full-path'] for x in container.iter() if x.tag.endswith('rootfile'))
        package=ET.fromstring(z.read(package_path));ns={'o':'http://www.idpf.org/2007/opf','h':'http://www.w3.org/1999/xhtml'}
        items={x.attrib['id']:x.attrib for x in package.findall('o:manifest/o:item',ns)};bodies=[]
        covers=[x for x in items.values() if 'cover-image' in x.get('properties','').split()]
        assert len(covers)==1,'Expected exactly one declared cover image'
        assert z.read(str(Path(package_path).parent/covers[0]['href']))==cover.read_bytes(),'Embedded cover differs from approved asset'
        for ref in package.findall('o:spine/o:itemref',ns):
            item=items[ref.attrib['idref']]
            if 'nav' in item.get('properties','').split():continue
            page=ET.fromstring(z.read(str(Path(package_path).parent/item['href'])))
            bodies.append(ET.tostring(page.find('h:body',ns),encoding='unicode',method='text'))
    assert ' '.join(' '.join(bodies).split())==expected,'EPUB reading order differs from Markdown'
    official=ROOT/'final/EMERGENCE-BOOK-I.epub'
    shutil.copy2(target,official)
    return {'file':target.name,'official_file':str(official.relative_to(ROOT)),'sha256':digest(target),'cover':str(cover.relative_to(ROOT)),'cover_sha256':digest(cover),'validation':'EPUBCheck passed; complete spine text matches Markdown rendering; embedded cover matches selected asset'}
def main():
    protected=check_sources();structure=json.loads((HERE/'structure.json').read_text())
    assert len(structure)==45
    assert all(r['treatment']!='pending' for r in structure)
    assert {n for r in structure for n in r['source_chapters']} == set(range(1,48)), 'Source chapter coverage is incomplete'
    source=(ROOT/'manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md').read_text()
    confession=source.split('# Movement I\n',1)[1].split('\n## ',1)[0].strip()
    sections=[(HERE/'opening.md').read_text().strip(),(ROOT/'final/license.md').read_text().strip()];frames=[];chapters=[];total=words(confession)
    for m,roman in enumerate(ROMANS,1):
        sections.append('# Movement '+roman)
        if m==1:sections.append(confession)
        path=HERE/'frames'/f'{m:02d}-movement-{roman.lower()}.md';frame=path.read_text().strip();sections.extend([frame,'<div class="page-break"></div>']);total+=words(frame)
        frames.append({'movement':roman,'file':str(path.relative_to(HERE)),'words':words(frame),'sha256':digest(path)})
        for r in structure:
            if r['movement']!=m:continue
            path=HERE/r['file'];text=path.read_text().strip();assert text.startswith('## ')
            sections.append(text);w=words(text);total+=w
            chapters.append({**r,'words':w,'sha256':digest(path)})
    sections.append((HERE/'afterword.md').read_text().strip())
    assembled='\n\n'.join(sections)+'\n';output=HERE/'EMERGENCE-BOOK-I.md'
    output.write_text(assembled)
    if (ROOT/'final/EMERGENCE-BOOK-I.md').exists():shutil.copyfile(output,ROOT/'final/EMERGENCE-BOOK-I.md')
    assert assembled.count('This is the third time I’ve seen the world end.')==1
    assert assembled.count('This time, it was because of me.')==1
    assert assembled.count('Later, I would give it a number.')==1
    assert len(re.findall(r'^# Movement ',assembled,re.M))==5
    assert len(re.findall(r'^## ',assembled,re.M))==45
    assert 'nine minutes before Tariq' not in assembled and '13:58' not in assembled
    assert 'Selection unrecorded.' in assembled and 'Those are my maybes.' in assembled
    manifest={'status':'Author-accepted canonical memoir Book I (45 chapters), including December repairs, editorial/polish revisions, Movement III pressure pass and chronological May 2043 concert chapter, with the three accepted dialogue revisions','date':'2026-12-07','baseline':'manuscript/book-i-memoir-draft-2026-10-28/COLLAPSE-BOOK-I-MEMOIR-DRAFT.md','baseline_sha256':digest(ROOT/'manuscript/book-i-memoir-draft-2026-10-28/COLLAPSE-BOOK-I-MEMOIR-DRAFT.md'),'acceptance_baseline_text':'manuscript/COLLAPSE-BOOK-I--.md','superseded_edition_archive':'final/archive/before-book-i-voice-2026-12-07/','chapter_count':45,'movement_count':5,'narrative_words_including_frames_and_confession':total,'word_count_method':'Whitespace words excluding headings, fenced-code delimiters, scene/page markup; includes dialogue labels, dates, frames and confession; excludes front matter and Afterword','reading_copy':output.name,'reading_copy_sha256':digest(output),'protected_files_unchanged':protected,'frames':frames,'chapters':chapters}
    manifest['license']={'name':'CC BY 4.0','url':'https://creativecommons.org/licenses/by/4.0/','scope':'Text and cover artwork','notice':'final/license.md','notice_sha256':digest(ROOT/'final/license.md')}
    if '--epub' in sys.argv:manifest['epub']=epub(output)
    else:manifest['epub_status']='EPUB not rebuilt by this invocation; consult README for the current reading edition'
    (HERE/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:manifest[k] for k in ['chapter_count','movement_count','narrative_words_including_frames_and_confession','protected_files_unchanged']},indent=2))
if __name__=='__main__':main()
