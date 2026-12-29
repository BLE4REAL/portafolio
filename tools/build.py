"""Rebuild the existing static portfolio. Run from any directory; no dependencies."""
from pathlib import Path
import json
from hashlib import sha256
from html import escape as esc

repo=Path(__file__).resolve().parents[1]
root=repo/'docs'
versions={name:sha256((root/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()[:12] for name in ('styles.css','app.js')}
all_projects=json.loads((repo/'content/projects.json').read_text(encoding='utf-8'))
projects=[p for p in all_projects if p.get('published', True)]
for p in all_projects:
    if not p.get('published', True):
        route=root/'projects'/f"{p['slug']}.html"
        assert route.resolve().parent == (root/'projects').resolve()
        route.unlink(missing_ok=True)

def image(asset,prefix=''):
    return f'{prefix}assets/image{asset}.webp' if isinstance(asset,int) else f'{prefix}assets/{asset}'
def head(title,description,prefix='',cover=5):
    cover_url=image(cover)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#10090b">
<title>{esc(title)} · BLE</title><meta name="description" content="{esc(description)}"><meta property="og:title" content="{esc(title)} · BLE"><meta property="og:description" content="{esc(description)}"><meta property="og:type" content="website"><meta property="og:image" content="https://ble4real.github.io/portafolio/{cover_url}"><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/fonts/fonts.css"><link rel="stylesheet" href="{prefix}styles.css?v={versions['styles.css']}"><script defer src="{prefix}app.js?v={versions['app.js']}"></script></head>
<body><a class="skip" href="#main">Skip to content</a>'''
def header(prefix=''):
    return f'''<header class="site-header"><div class="brand">BLE<span>3D Artist &amp; Modeler</span></div></header>'''
def footer(prefix=''):
    return f'''
<dialog class="lightbox" aria-label="Enlarged artwork"><button type="button" class="close-lightbox">Close image</button><img  alt=""><p></p></dialog></body></html>'''
chevron='<svg aria-hidden="true" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"><path d="M3 16h25M17 5l11 11-11 11"/></svg>'

def frame(i,p):
    caption=next(im[1] for im in p['images'] if im[0]==p['cover'])
    position = 'center' if i==0 else 'next' if i==1 else 'prev' if i==len(projects)-1 else 'hidden'
    title=esc(p['title'])
    movie='<video muted loop playsinline preload="none" poster="assets/image2.webp" src="assets/corner-cafe.mp4" aria-label="Corner Café assembly and orbit" hidden></video>' if p['slug']=='corner-cafe' else ''
    return f'''<div class="frame" data-position="{position}" data-slug="{p['slug']}" data-title="{title}" aria-hidden="{str(i!=0).lower()}">
    <img draggable="false" src="{image(p['cover'])}" alt="{esc(caption)}" fetchpriority="{'high' if i==0 else 'auto'}">
    {movie}</div>'''

def gallery(j,p):
    images=list(p['images'])
    if p['slug']=='corner-cafe':
        images.insert(0,(2,'Corner Café animation'))
    return ''.join(thumb(i,im,j,len(images)) for i,im in enumerate(images))

def thumb(i,im,project,count):
    angle=(i/(count-1)-.5)*68 if count>1 else 0
    movie='data-movie' if im[1]=='Corner Café animation' else ''
    return f'''<button type="button" class="thumb" {movie} style="--angle:{angle:.2f}deg" data-project="{project}" {'hidden' if project else ''} aria-label="Show {esc(im[1])}" aria-pressed="{str(i==0).lower()}">
    <img draggable="false" alt="" src="{image(im[0])}"></button>'''

index=head('3D modeling','Juan Esteban Araujo Ortiz (BLE). 3D art, stylized characters, UX/UI and interactive design. Based in Medellín, Colombia.')+header()+f'''
<main id="main"><section class="reel" aria-label="Project reel" aria-roledescription="carousel">
<h1 class="sr-only">Juan Esteban Araujo Ortiz · 3D modeling</h1>
<div class="stage">
    <div class="frames">{''.join(frame(i,p) for i,p in enumerate(projects))}</div>
    <button type="button" class="step previous" aria-label="Previous project">{chevron}</button>
    <button type="button" class="step next" aria-label="Next project">{chevron}</button>
</div>
<div class="caption"><h2>{esc(projects[0]['title'])}</h2><button class="playback" type="button" aria-label="Pause animation" hidden></button></div>
<div class="reel-bar" role="progressbar" aria-label="Project position" aria-valuemin="0" aria-valuemax="{len(projects)}" aria-valuenow="1"></div>
<p class="sr-only" aria-live="polite" aria-atomic="true" id="current-frame"></p>
<div class="stock"><div class="strip" role="group" aria-label="Choose a view">{''.join(gallery(j,p) for j,p in enumerate(projects))}</div></div>
</section>
<section id="about" class="profile" aria-labelledby="about-title">
<h2 id="about-title">Hi, I’m Juan.</h2>
<p class="intro">I’m Juan Esteban Araujo Ortiz, also known as BLE, a 3D artist and designer from Medellín, Colombia. I study Ingeniería en Diseño de Entretenimiento Digital at Universidad Pontificia Bolivariana.</p>
<div class="disciplines">
<div><h3>3D art &amp; animation</h3><p>I take characters, props and environments from sketches to textured models. I also explore rigging, animation and real-time effects.</p><small>Blender · Maya · Substance 3D Painter · Unity</small></div>
<div><h3>UX/UI &amp; visual design</h3><p>I design interfaces and interactive prototypes. For a university project, I helped design how people write and browse reviews.</p><small>Figma · Illustrator · Procreate</small><a class="subtle-link" href="https://www.figma.com/design/lFUqKUUhGNSNw4LWYO39KG/Untitled?node-id=0-1&amp;p=f" target="_blank" rel="noopener noreferrer">Explore the UX/UI project in Figma</a></div>
<div><h3>Creative coding</h3><p>I use code to make generative art, exploring how movement and interaction change an image.</p><small>JavaScript · p5.js</small></div>
</div></section>
<section id="contact" class="contact"><h2>Get in touch.</h2><p>arajuanes405@gmail.com</p></section></main></body></html>'''
(root/'index.html').write_text(index,encoding='utf-8')

def figure(im,eager=False):
    n,caption=im[:2]
    width,height=im[2:4] if len(im)>=4 else (1600,900)
    return f'''<figure class="gallery-item"><button type="button" class="artwork-open" data-image="{image(n,'../')}" data-caption="{esc(caption)}" aria-label="Enlarge: {esc(caption)}"><img src="{image(n,'../')}" alt="{esc(caption)}" loading="{'eager' if eager else 'lazy'}" width="{width}" height="{height}"></button><figcaption>{esc(caption)}</figcaption></figure>'''
for i,p in enumerate(projects):
    cheni=p['slug']=='cheni'
    body=head(p['title'],p['intro'],'../',p['cover'])+header('../')
    body+=f'''<main id="main" class="project-page"><a class="back-link" href="../index.html">Back to portfolio</a><div class="project-heading"><h1>{esc(p['title'])}</h1><p class="project-kind">{esc(p['kind'])}</p><p class="project-intro">{esc(p['intro'])}</p></div>'''
    if cheni:body+='<h2 class="case-section-title">Original concept</h2>'
    body+='<section class="project-gallery lead-gallery" aria-label="Main artwork">'+figure(p['images'][0],True)+'</section>'
    body+=f'''<section class="case-overview" aria-label="Project context"><div><h2>Project objective</h2><p>{esc(p['objective'])}</p></div><div><h2>My contribution</h2><p>{esc(p['contribution'])}</p><p class="tools">{' · '.join(esc(t) for t in p['tools'])}</p></div></section>'''
    rest=p['images'][1:]
    if cheni:
        body+='<section class="case-process" aria-labelledby="concept-title"><h2 class="case-section-title" id="concept-title">Concept — back view</h2><div class="project-gallery">'+''.join(figure(im) for im in rest if im[0]==21)+'</div></section>'
        body+='<section class="case-process" aria-labelledby="current-title"><h2 class="case-section-title" id="current-title">Current 3D version</h2><p class="section-intro">The existing model, shown in Blender. A new 3D version is in development; no images of that version are shown here.</p><div class="project-gallery">'+''.join(figure(im) for im in rest if im[0]!=21)+'</div></section>'
    elif rest:
        body+='<section class="case-process" aria-labelledby="process-title"><h2 class="case-section-title" id="process-title">Selected views &amp; process</h2><div class="project-gallery">'+''.join(figure(im) for im in rest)+'</div></section>'
    for file,poster,title,desc in p.get('videos',[]):
        body+=f'''<section class="film"><h2>{esc(title)}</h2><video controls playsinline preload="none" poster="{image(poster,'../')}" aria-label="{esc(title)}"><source src="../assets/{file}" type="video/mp4"><p>Your browser does not support this video. <a href="../assets/{file}">Download the video</a>.</p></video><p>{esc(desc)}</p><a class="subtle-link" href="../assets/{file}" download>Download video</a></section>'''
    for file,poster,title,desc in p.get('models',[]):
        body+=f'''<section class="model-section"><h2>{esc(title)} in 3D</h2><div class="model-shell"><model-viewer src="../assets/{file}" poster="{image(poster,'../')}" alt="Interactive 3D model of {esc(title)}" camera-orbit="{esc(p.get('model_orbit', 'auto 75deg auto'))}" camera-controls touch-action="pan-y" shadow-intensity="1" exposure="1" loading="lazy" reveal="interaction"><button type="button" slot="poster" class="model-poster" style="background-image:url('{image(poster,'../')}')"><span>Load interactive 3D model</span></button><div slot="progress-bar" class="model-progress">Loading 3D model…</div></model-viewer><p class="model-error" hidden>The 3D preview could not load. You can download the original model below.</p></div><p>{esc(desc)} Drag to rotate, pinch or scroll to zoom. Keyboard arrow keys rotate the model after loading.</p><a class="subtle-link" href="../assets/{file}" download>Download original GLB</a></section>'''
    reference=p.get('reference')
    if reference:
        body+=f'''<p class="project-reference">Reference: <a href="{esc(reference['url'])}" target="_blank" rel="noopener noreferrer">{esc(reference['label'])}</a></p>'''
    nxt=projects[(i+1)%len(projects)]
    body+=f'''<section class="credits"><h2>Credits &amp; project status</h2><p>{esc(p['credits'])}</p><p class="project-status"><strong>Status.</strong> {esc(p['status'])}</p></section><nav class="project-pagination" aria-label="More projects"><a href="{nxt['slug']}.html"><span>Next project</span>{esc(nxt['title'])}</a></nav></main>'''
    if p.get('models'):body+='<script type="module" src="../assets/vendor/model-viewer.min.js"></script>'
    (root/'projects'/f"{p['slug']}.html").write_text(body+footer('../'),encoding='utf-8')
print(f'Updated homepage and all {len(projects)} project routes. No assets removed.')
