"""Check local routes, anchors and preservation of the supplied media."""
from pathlib import Path
import json
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root=Path(__file__).resolve().parents[1]/'docs'
class Page(HTMLParser):
    def __init__(self,path):
        super().__init__();self.refs=[];self.ids=set();self.h1=0
        self.frames=[];self.thumbs=[];self.active=[]
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if attrs.get('class')=='frame':
            self.frames.append(attrs.get('data-slug'))
            if attrs.get('data-position')=='center': self.active.append(attrs.get('data-slug'))
        if attrs.get('class')=='thumb':
            self.thumbs.append((attrs.get('data-project'),'hidden' in attrs,attrs.get('aria-label'),attrs.get('aria-pressed')))
        if tag=='h1':self.h1+=1
        if 'id' in attrs:self.ids.add(attrs['id'])
        for k in ('href','src','poster'):
            if attrs.get(k):self.refs.append(attrs[k])
pages={p.resolve():Page(p) for p in root.rglob('*.html')}
media=set();errors=[]
for path,page in pages.items():
    if page.h1!=1:errors.append(f'{path.name}: expected one h1')
    for ref in page.refs:
        u=urlsplit(ref)
        if u.scheme:continue
        target=(path.parent/unquote(u.path)).resolve() if u.path else path
        if not target.exists():errors.append(f'{path.name}: missing {ref}')
        if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append(f'{path.name}: missing anchor {ref}')
        media.add(target.name)
expected={*(f'image{i}.webp' for i in range(1,40)),*(f'media{i}.mp4' for i in range(1,7)),*(f'model3d{i}.glb' for i in range(1,4)),'aizawa-hero.png','aizawa-detail.png','aizawa-equations.svg','aizawa-turntable.mp4','aizawa-attractor.glb'}
missing={name for name in expected if not (root/'assets'/name).is_file()}
if missing:errors.append(f'Missing preserved source media: {missing}')
projects=json.loads((root.parent/'content/projects.json').read_text(encoding='utf-8'))
expected_routes={root.resolve()/'index.html'} | {(root/'projects'/f"{p['slug']}.html").resolve() for p in projects if p.get('published',True)}
if set(pages)!=expected_routes:errors.append('Generated routes differ from published project selection')
selection=[p for p in projects if p.get('published',True)]
home=pages[(root/'index.html').resolve()]
links=[p['slug'] for p in selection]
thumbs=[(str(j),j!=0,'Show '+im[1],str(i==0).lower()) for j,p in enumerate(selection) for i,im in enumerate(([(p['cover'],p['title']+' animation')] if p.get('reel_video') else [])+p['images'])]
if home.frames!=links or home.active!=links[:1] or home.thumbs!=thumbs:
    errors.append('Project reel, active frame or thumbnail order differs from published selection')
assert not errors,'\n'.join(errors)
print(f'PASS: {len(pages)} selected routes, project reel, local links and anchors; original media and Aizawa assets preserved.')
