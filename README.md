# Who Owns the Means of Work?
## An Analytical Atlas of Worker Ownership in Catalunya

Final project by Boryana Ivanova for Labor & the Digital, December 2026.

### Open the website
This is the built version, not a scaffold. Unzip the archive and open the `worker-ownership-atlas` folder in VS Code. From its terminal run:

```sh
python3 scripts/serve.py
```

Open http://127.0.0.1:8000/ in a browser. If another server is already running from this project's `site/` directory, simply refresh that page. No npm install, external map tiles, CDN or API credentials are required. The standalone HTML preview can also be opened directly in your browser.

### Project layout
- `site/index.html`: complete six-chapter essay and scroll scenes.
- `site/css/style.css`: editorial identity, responsive layout and geometric collage.
- `site/js/story.js`: scroll-triggered charts, map zoom, map selection, and courier annotations.
- `site/js/geometry-data.js`, `site/js/streets-data.js`: local web-ready boundaries and Barcelona streets.
- `site/assets/`: self-hosted fonts and visual assets.
- `site/data/`: aggregate Catalan cooperative register data and source geography used in the analysis.
- `content/`: agreed narrative, storyboard and earlier narrative for reference.
- `research/`: data provenance, regional data, source geography.
- `scripts/`: reproducible page and map preparation.

Only publish `site/` if deploying. The original raw register and OSM PBF are not included in this archive. Earlier prototypes are not overwritten.

### Editing and data
The essay is generated from the agreed narrative and storyboard by `python3 scripts/build_page.py`; the final HTML can also be edited directly (rebuilding will overwrite such edits). Map geometry generation uses the local research inputs and `scripts/build_maps.py`; the Barcelona street preparation requires the source OSM file and GDAL, as shown in `scripts/build_streets.py`.

The European totals are CECOP network totals, not a Europe-wide census. Spanish 2024 enterprise totals reported nationally and regionally differ by 100; the discrepancy is disclosed rather than silently adjusted. Catalan register counts refer to records in the snapshot updated 8 December 2026, not a verified count of currently active enterprises. See the sources and methods section and research provenance.

The new monochrome sector photographs are AI-generated illustrative studies, not documentary images of the cooperatives. They are provisional until the preferred documentary photos' rights and credits are confirmed. The Barcelona context map uses boundary and street data; the referenced scholarly map informs the visual identity, not the measured cooperative distribution. Scholarly citations and the remaining image credits should be reviewed before final submission.
