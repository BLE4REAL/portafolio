"""Rebuild the existing static portfolio. Run from any directory; no dependencies."""
from pathlib import Path
import json
from html import escape as esc

repo=Path(__file__).resolve().parents[1]
root=repo/'docs'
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
<title>{esc(title)} · BLE</title><meta name="description" content="{esc(description)}"><meta property="og:title" content="{esc(title)} · BLE"><meta property="og:description" content="{esc(description)}"><meta property="og:type" content="website"><meta property="og:image" content="https://ble4real.github.io/portafolio/{cover_url}"><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/fonts/fonts.css"><link rel="stylesheet" href="{prefix}styles.css"><script defer src="{prefix}app.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a>'''
def header(prefix=''):
    return f'''<header class="site-header"><a class="brand" href="{prefix}index.html" aria-label="BLE home">BLE<i aria-hidden="true"></i><span>3D Artist &amp; Modeler</span></a></header>'''
def footer(prefix=''):
    return f'''<footer><a class="brand" href="{prefix}index.html">BLE</a><p>Juan Esteban Araujo Ortiz<br>Medellín, Colombia</p><a href="mailto:arajuanes405@gmail.com">Email BLE</a></footer>
<dialog class="lightbox" aria-label="Enlarged artwork"><button type="button" class="close-lightbox">Close image</button><img  alt=""><p></p></dialog></body></html>'''
spark='<svg aria-hidden="true" viewBox="0 0 80 80" fill="currentColor"><path d="M38 0h5l3 26 22-17 4 5-17 21 25 2v6l-25 3 17 20-5 5-21-16-3 25h-6l-3-25L13 72l-5-5 17-21-25-3v-6l25-3L9 13l4-5 21 18Z"/></svg>'
chevron='<svg aria-hidden="true" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"><path d="M3 16h25M17 5l11 11-11 11"/></svg>'

def frame(i,p):
    caption=next(im[1] for im in p['images'] if im[0]==p['cover'])
    position = 'center' if i==0 else 'next' if i==1 else 'prev' if i==len(projects)-1 else 'hidden'
    title=esc(p['title'])
    return f'''<a class="frame" data-position="{position}" data-slug="{p['slug']}" href="projects/{p['slug']}.html" draggable="false" tabindex="{0 if i==0 else -1}" aria-hidden="{str(i!=0).lower()}">
    <img draggable="false" src="{image(p['cover'])}" alt="{esc(caption)}" fetchpriority="{'high' if i==0 else 'auto'}">
    <div class="frame-copy"><h2>{title}</h2></div></a>'''

def thumb(i,im,project):
    return f'''<button type="button" class="thumb" data-project="{project}" {'hidden' if project else ''} aria-label="Show {esc(im[1])}" aria-pressed="{str(i==0).lower()}">
    <img draggable="false" alt="" src="{image(im[0])}"><span>{i+1:02}</span></button>'''

index=head('3D modeling','Juan Esteban Araujo Ortiz (BLE). 3D art, stylized characters, UX/UI and interactive design. Based in Medellín, Colombia.')+header()+f'''
<main id="main"><section class="reel" aria-label="Project reel" aria-roledescription="carousel">
<h1 class="sr-only">Juan Esteban Araujo Ortiz · 3D modeling</h1>
<div class="stage">
    <div class="frames">{''.join(frame(i,p) for i,p in enumerate(projects))}</div>
    <div class="tape" aria-hidden="true"></div>
    <svg class="doodles" aria-hidden="true" viewBox="0 0 150 140" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
        <path d="M45 32Q52 3 56 4T53 33L80 17 61 39 88 51 58 48 57 81 43 51 12 61 37 42 17 18Z"/>
        <path d="M104 63Q101 88 84 90Q101 93 100 118Q106 94 126 92Q104 87 104 63Z"/>
    </svg>
    <button type="button" class="step previous" aria-label="Previous project">{chevron}</button>
    <button type="button" class="step next" aria-label="Next project">{chevron}</button>
</div>
<div class="reel-bar"><h2>{spark}Project views</h2><div class="rule"></div>
    <div class="counter" aria-hidden="true"><b>01</b> / {len(projects[0]['images']):02}</div>
    <p class="sr-only" aria-live="polite" aria-atomic="true" id="current-frame"></p></div>
<div class="stock"><div class="strip" role="group" aria-label="Choose a view">{''.join(thumb(i,im,j) for j,p in enumerate(projects) for i,im in enumerate(p['images']))}</div></div>
</section>
<section id="about" class="profile" aria-labelledby="about-title"><div class="profile-title"><h2 id="about-title">Hi, I’m Juan.<br><span>Meet the person<br>behind the work.</span></h2></div><div class="profile-body"><p class="intro">I’m Juan Esteban Araujo Ortiz, also known as BLE, from Medellín, Colombia. I’m studying Ingeniería en Diseño de Entretenimiento Digital at Universidad Pontificia Bolivariana. My work brings together 3D art, UX/UI and interactive design.</p><p class="intro">I’m especially drawn to stylized characters: taking an idea from a sketch to a model, then giving it texture and form. I also explore how people interact with digital experiences, through interface design and creative coding.</p><h3>3D art &amp; animation</h3><p class="tools">Character design, modeling, UVs and texturing are my main focus, alongside props and environments. I also work with rigging, animation and real-time effects. Each project identifies any autorig assistance and assets made by others.</p><h3>UX/UI &amp; interactive design</h3><p class="tools">I design interfaces and prototypes in Figma, working with color, typography and the way people move through a screen. In a collaborative university project, I worked on interfaces for writing and browsing reviews.</p><a class="subtle-link" href="https://www.figma.com/design/lFUqKUUhGNSNw4LWYO39KG/Untitled?node-id=0-1&amp;p=f" target="_blank" rel="noopener noreferrer">Explore the UX/UI project in Figma</a><h3>Visual design &amp; creative coding</h3><p class="tools">My work also includes logo design in Illustrator and generative art with JavaScript and p5.js, exploring image, movement and interaction.</p><h3>Tools I work with</h3><p class="tools">Blender · Maya · Substance 3D Painter · Procreate · Unity · Figma · Illustrator · JavaScript / p5.js</p><p class="profile-name">Juan Esteban Araujo Ortiz · BLE<br>3D Art · UX/UI · Interactive Design<br>Medellín, Colombia</p></div></section>
<section id="contact" class="contact"><h2>Get in touch.</h2><a class="contact-email" href="mailto:arajuanes405@gmail.com">arajuanes405@gmail.com</a></section></main>'''+footer()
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
