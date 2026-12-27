"""Render the approved narrative into the site HTML. Only standard-library Python required."""
import re,html,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=(root/'content/narrative-current.md').read_text()
def md(s):
    s=html.escape(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'\*(.+?)\*',r'<em>\1</em>',s)
    s=re.sub(r'https?://[^\s<>]+',lambda m:f'<a href="{m.group(0).rstrip(".,")}" target="_blank" rel="noopener">{m.group(0).rstrip(".,")}</a>'+m.group(0)[len(m.group(0).rstrip(".,")):],s)
    return s
def paras(s):
    return ''.join('<p>'+md(p.strip())+'</p>' for p in s.strip().split('\n\n') if p.strip())
def sec(name,nextname):
    return src.split(name+'\n\n',1)[1].split(nextname,1)[0].strip()
def blocks(s): return s.split('\n\n')
intro=sec('## I. Ownership, Technology and Work','## II.')
i=blocks(intro)
geo=sec('## II. An Alternative Economic Geography','### Europe')
e=blocks(sec('### Europe','### Spain'))
s=blocks(sec('### Spain','### The Catalan landscape'))
c=blocks(sec('### The Catalan landscape','## III. Anatomy'))
a=blocks(sec('## III. Anatomy of a Cooperative Economy','## IV.'))
tech=sec('## IV. From Enterprise Ownership to Technological Ownership','## V.')
t=blocks(tech)
case=sec('## V. Ownership in Practice','### Mensakas')
mens=sec('### Mensakas','### Les Mercedes')
les=sec('### Les Mercedes','### A comparative perspective')
comp=blocks(sec('### A comparative perspective','## VI.'))
end=blocks(sec('## VI. Rethinking Worker Ownership','## Methodology'))
methods=sec('## Methodology and reflective note (working draft)','## Working references')
refs=sec('## Working references','## Design references')
design=src.split('## Design references to credit in the reflective brief\n\n')[1].strip()
def textstep(id,title,paragraphs):
    return f'<div class="step" data-scene="{id}" id="scene-{id}"><h3>{title}</h3>'+paras('\n\n'.join(paragraphs))+'</div>'
def sectionhead(n,title):
    return f'<header class="chapter-head"><div class="chapter-number">{n}.</div><h2>{title}</h2></header>'
h='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="A critical digital essay on worker ownership, technology and cooperative economic geography in Catalunya.">
<meta name="author" content="Boryana Ivanova">
<title>Who Owns the Means of Work? — An Analytical Atlas</title>
<link rel="stylesheet" href="css/style.css">
<script defer src="js/geometry-data.js"></script><script defer src="js/streets-data.js"></script><script defer src="js/story.js"></script>
</head><body>
<a class="skip-link" href="#ownership">Skip to essay</a>
<header class="masthead"><a class="wordmark" href="#top">Worker Ownership Atlas</a><nav aria-label="Chapters"><a href="#ownership" aria-label="Ownership, Technology and Work">I</a><a href="#geography" aria-label="An Alternative Economic Geography">II</a><a href="#anatomy" aria-label="Anatomy of a Cooperative Economy">III</a><a href="#technology" aria-label="From Enterprise Ownership to Technological Ownership">IV</a><a href="#practice" aria-label="Ownership in Practice">V</a><a href="#rethinking" aria-label="Rethinking Worker Ownership">VI</a><a class="sources-link" href="#sources">Sources</a></nav><span class="course">Labor &amp; the Digital</span><div class="progress" aria-hidden="true"></div></header>
<main id="top">
<section class="cover" aria-labelledby="main-title"><div class="cover-inner"><div class="cover-rule"><span>Boryana Ivanova</span><span>December 2026</span></div>
<h1 id="main-title">Who owns<br>the <em>means</em><br><em>of work?</em></h1>
<div class="cover-bottom"><p>An Analytical Atlas of Worker<br class="desktop-break"> Ownership in Catalunya</p><a class="begin" href="#ownership">Begin reading <span aria-hidden="true">↓</span></a></div></div><div class="cover-mark" aria-hidden="true"><div></div><div></div><div></div><div></div></div></section>
<section id="ownership" class="chapter intro-chapter">'''
h+=sectionhead('I','Ownership, Technology and Work')
intro_html=paras('\n\n'.join(i[:3]))
intro_html=intro_html.replace('Terranova (2014)','<a href="https://effimera.org/red-stack-attack-algorithms-capital-and-the-automation-of-the-common-di-tiziana-terranova/" target="_blank" rel="noopener">Terranova (2014)</a>')
h+='<div class="prose prose-lead">'+intro_html+'</div><blockquote class="research-question">'+md(i[3].strip('*'))+'</blockquote><div class="prose">'+paras('\n\n'.join(i[4:]))+'</div></section>'
h+='<section id="geography" class="chapter geo-chapter">'+sectionhead('II','An Alternative Economic Geography')+'<div class="prose">'+paras(geo)+'</div>'
h+='<div class="story-grid" data-story="geography"><figure class="stage geo-stage" aria-label="Scroll-driven maps of European, Spanish and Catalan cooperative economies"><div class="figure-meta"><span id="map-location">Europe · CECOP network</span></div><div class="map-heading europe-heading"><div class="big-number" id="map-number">42,856<span class="number-label"> cooperatives</span></div><div id="map-unit">1.3 million+ people working</div></div><div class="map-frame"><svg id="atlas-map" class="atlas-map" role="img" aria-label="Map of Europe, Spain and Catalunya" viewBox="-1500 -8500 4500 4400" preserveAspectRatio="xMidYMid meet"></svg><div id="map-tip" class="map-tip" hidden></div><div id="canary-inset" class="canary-inset" hidden><svg id="canary-map" role="img" aria-label="Canary Islands inset"></svg><span>Canary Islands</span></div><div id="map-key" class="map-key"></div><div class="map-landmark" id="map-context"></div></div><div id="europe-composition" class="europe-composition"><div class="composition-grid" id="europe-units" aria-label="72 percent worker cooperatives, 27 percent social cooperatives, 1 percent cooperatives of self-employed workers"></div><div class="composition-legend"><div><span class="swatch purple"></span><strong>72%</strong> worker cooperatives</div><div><span class="swatch lilac"></span><strong>27%</strong> social cooperatives</div><div><span class="swatch yellow"></span><strong>1%</strong> self-employed workers</div></div></div><div class="map-interaction" id="map-interaction" hidden><label for="map-select" id="map-select-label">Explore regions</label><select id="map-select"><option value="">Select a location</option></select><output id="map-selection" aria-live="polite"></output></div><figcaption id="map-caption">CECOP network, 2022–2023. Geography is context; country-level counts are not supplied.</figcaption></figure><div class="steps">'
h+=textstep('europe','Europe',e[:2])
h+=textstep('spain-count','Spain',s[:2]+[s[2].split(' When we look at employment')[0]+'.' if not s[2].split(' When we look at employment')[0].endswith('.') else s[2].split(' When we look at employment')[0]])
h+=textstep('spain-jobs','Employment',['When we look at employment, the Basque Country leads with 64,812 direct worker-member jobs, followed by Andalucía (52,828), Catalunya (47,829) and Valencia (46,570).',s[3]])
h+=textstep('catalunya','The Catalan landscape',c[:2])
h+=textstep('barcelona','Barcelona and beyond',c[2:])
h+='</div></div><div class="statement"><p>'+md(e[2].strip('*'))+'</p></div>'
h+='<div class="story-grid waffle-story" data-story="waffle"><figure class="stage waffle-stage"><div class="figure-meta"><span>Catalunya · cooperative register</span></div><div class="map-heading"><div class="big-number" id="waffle-number">3,654</div><div id="waffle-unit">worker-cooperative records</div></div><div class="waffle-frame"><canvas id="waffle" role="img" aria-label="3,654 worker-cooperative register records grouped by Barcelona city and province"></canvas></div><div class="waffle-key"><span><i class="swatch purple"></i>Barcelona city · 25.4%</span><span><i class="swatch blue"></i>Rest of Barcelona province · 48.5%</span><span><i class="swatch ochre"></i>Rest of Catalunya · 26.1%</span></div><figcaption>One square = one worker-cooperative register record. Locations are municipalities of registration, not workplaces; counts are not adjusted for population. Source: Generalitat de Catalunya, register updated December 8, 2026.</figcaption></figure><div class="steps">'
h+=textstep('all','Barcelona city',['Barcelona city accounts for 928 of the 3,654 worker-cooperative register records (25.4%).'])
h+=textstep('province','Beyond the city',['Nearly half of Catalunya’s worker-cooperative records (1,773, or 48.5%) are found elsewhere in Barcelona province, beyond the capital itself.'])
h+=textstep('other-provinces','Across the other provinces',['The remaining 953 records (26.1%) are registered in the provinces of Girona, Lleida and Tarragona, illustrating the territorial reach of worker ownership across Catalunya.'])
h+='</div></div></section>'
h+='<section class="chapter anatomy" id="anatomy"><header class="chapter-head anatomy-head"><div class="chapter-number">III.</div><div><h2>Anatomy of a<br><em>Cooperative Economy</em></h2><p>'+md(a[0])+'</p></div></header><div class="story-grid collage-story" data-story="collage"><figure class="stage collage-stage"><div class="figure-meta"><span>Catalunya · economic sectors</span></div><div class="collage" id="collage"><div class="collage-piece services"><div class="photo-crop service-photo" aria-label="Illustrative monochrome image of printing work"></div><div class="tile-stat"><div>69.9<span>%</span></div><span>Services · 2,553</span></div></div><div class="collage-piece industry"><div class="photo-crop industry-photo" aria-label="Illustrative monochrome image of industrial work"></div><div class="tile-stat"><div>14.0<span>%</span></div><span>Industry · 513</span></div></div><div class="collage-piece construction"><div class="photo-crop construction-photo" aria-label="Illustrative monochrome image of construction workers"></div><div class="tile-stat"><div>13.3<span>%</span></div><span>Construction · 486</span></div></div><div class="collage-piece agriculture"><div class="photo-crop agriculture-photo" aria-label="Illustrative monochrome image of agricultural workers"></div><div class="tile-stat"><div>2.8<span>%</span></div><span>Agriculture · 102</span></div></div></div><div id="sector-bar" class="sector-bar" role="img" aria-label="Services 69.9%, industry 14%, construction 13.3%, agriculture 2.8%"><div style="flex:2553" class="purple"></div><div style="flex:513" class="blue"></div><div style="flex:486" class="ochre"></div><div style="flex:102" class="green"></div></div></figure><div class="steps">'
h+=textstep('services','Services',['Services dominate the register (2,553 records, 69.9%).'])
h+=textstep('industry','Industry and construction',['Cooperatively organized work also encompasses industrial production (513) and construction (486).'])
h+=textstep('agriculture','Agriculture',['Agricultural activities account for a further 102 records (2.8%). Worker ownership is not tied to any particular technological or economic sector.'])
h+='</div></div><div class="prose">'+paras('\n\n'.join(a[2:]))+'</div></section>'
h+='<section id="technology" class="chapter tech-chapter">'+sectionhead('IV','From Enterprise Ownership to Technological Ownership')+'<div class="prose">'+paras('\n\n'.join(t[:2]))+'</div>'
h+='<div class="story-grid courier-story" data-story="courier"><figure class="stage courier-stage"><div class="figure-meta"><span>Digital infrastructure</span></div><div class="courier-picture"><img src="assets/photos/courier.png" alt="Geometric monochrome collage of a bicycle courier in Barcelona"><div class="callout comm"><span>Communication</span><i></i></div><div class="callout order"><span>Incoming orders</span><i></i></div><div class="callout route"><span>Delivery routes</span><i></i></div></div></figure><div class="steps">'
h+=textstep("coordination","Coordination",[t[2],t[3].split(' But it can also')[0]])
h+=textstep("control","Control",["But it can also"+t[3].split(' But it can also')[1]])
h+='</div></div><div class="prose">' + paras(t[4])+'</div><div class="dimensions"><div class="dimension"><h3>Enterprise ownership</h3><p>Who owns the enterprise and participates in its governance?</p></div><div class="dimension"><h3>Technological ownership and governance</h3><p>Who owns the digital infrastructure and determines how it is developed and used?</p></div><div class="dimension"><h3>Control over the labor process</h3><p>Who determines how work is organized and performed?</p></div></div><div class="prose">'+paras('\n\n'.join(t[6:]))+'</div></section>'
h+='<section id="practice" class="chapter practice-chapter">'+sectionhead('V','Ownership in Practice')+'<div class="prose">'+paras(case)+'</div><figure class="city-figure"><div class="figure-meta"><span>Barcelona · urban context</span></div><svg id="city-map" role="img" aria-label="Map of Barcelona neighborhoods and streets, showing the shared urban context of both cooperatives"></svg><figcaption>Cartography inspired by Morcuende &amp; Lloberas (2022), Fig. 1. Neighborhood boundaries: Ajuntament de Barcelona; streets: © OpenStreetMap contributors (BBBike extract).</figcaption></figure>'
h+='<div class="case-pair"><article class="case"><div class="case-heading"><h3>Mensakas</h3><span>2018</span></div>'+paras(mens)+'</article><article class="case"><div class="case-heading"><h3>Les Mercedes</h3><span>2020</span></div>'+paras(les)+'</article></div><section class="comparison"><div class="prose"><h3>A comparative perspective</h3>'+paras(comp[0])+'</div><table class="compare-table"><thead><tr><th scope="col">Dimension</th><th scope="col">Mensakas</th><th scope="col">Les Mercedes</th></tr></thead><tbody>'
for line in comp[1].splitlines()[2:]:
    vals=[v.strip() for v in line.strip('|').split('|')]
    if len(vals)==3:h+='<tr><th scope="row">'+md(vals[0])+'</th><td>'+md(vals[1])+'</td><td>'+md(vals[2])+'</td></tr>'
h+='</tbody></table><p class="data-note">Source: Soto Aliaga et al. (2026), ethnographic fieldwork.</p><div class="prose">'+paras('\n\n'.join(comp[2:]))+'</div></section></section>'
h+='<section id="rethinking" class="chapter conclusion">'+sectionhead('VI','Rethinking Worker Ownership')+'<div class="prose conclusion-prose">'+paras('\n\n'.join(end[:-1]))+'</div><blockquote class="final-question">'+md(end[-1].strip('*'))+'</blockquote></section>'
h+='<footer id="sources" class="source-footer"><h2>Methodology &amp; sources</h2><details open><summary>Methodology</summary>'+paras(methods.replace('Retain the published values, flag the inconsistency, verify against an independent source before the final release, and do not silently reconcile it.','The enterprise figures are shown as printed and remain provisional pending independent reconciliation.'))+'</details><details><summary>Academic and data references</summary>'+paras(refs)+'</details><details><summary>Design and visual references</summary>'+paras(design)+'<p>Courier image: user-supplied conceptual imagery. Sector images: AI-generated illustrative studies. These images do not document actual cooperatives or historical events. Cartographic geometry: GISCO (2024), ICGC, Generalitat de Catalunya and Ajuntament de Barcelona. Road network: <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>; extract: BBBike.</p></details><p class="footer-end"><a href="#top">Back to top ↑</a><span>Boryana Ivanova · Final project for Labor &amp; the Digital · December 2026</span></p></footer></main></body></html>'
# A changed local asset gets a new URL, so browser caches cannot serve an older layout.
for asset in ('css/style.css','js/geometry-data.js','js/streets-data.js','js/story.js','assets/photos/courier.png'):
    version=hashlib.sha256((root/'site'/asset).read_bytes()).hexdigest()[:10]
    h=h.replace(f'"{asset}"',f'"{asset}?v={version}"')
(root/'site/index.html').write_text(h)
print('HTML created',len(h))
