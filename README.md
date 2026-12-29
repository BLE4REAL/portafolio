# BLE Portfolio

Portfolio of Juan Esteban Araujo Ortiz (BLE), built from the supplied 21-slide presentation. English content with five selected project pages and a personal About me section covering 3D art, UX/UI, visual design and creative coding. Original presentation media and the Aizawa study assets are preserved.

## Run locally

In the GitHub checkout, serve the docs folder using a static server, for example `python -m http.server 4174 --directory docs`, then open http://localhost:4174. A server is needed for the interactive models.

## Publish

GitHub Pages: repository Settings → Pages → Deploy from a branch → main → /docs → Save. The deployed website files are in docs/. No build service or account is required.

## Content

The original portfolio assets originate in BLE_Portfolio_Interactive_Final_v2.pptx. The Aizawa study is a new artist-created addition. Credits are retained on each project page. Vapo's supplied model has no textures. Acting-scene assets and Mixamo base models are attributed as provided. Do not infer a license granting reuse of portfolio artwork.

## Dependencies

The local model-viewer 4.3.1 bundle is from @google/model-viewer (Apache-2.0). Fonts: Archivo Black (via Fontsource), Barlow Condensed and Manrope, from Google Fonts, redistributed under their original Open Font License. Fonts and scripts are hosted locally; no analytics, tracking or external font requests.


## Project reel

The home page projects the published selection into a carousel and a numbered filmstrip. Drag either surface, use the arrow keys or choose a thumbnail. Open the central frame to visit the project. The filterable catalog remains available below the reel. The reel respects reduced motion and uses original cover assets. Its templates live in `tools/build.py`, interactions in `docs/app.js` and styles in `docs/styles.css`.

## Current portfolio

Selected work: VERT, Weathered Treasure Chest and Corner Café. Studies & exploration: BL3 and Aizawa Attractor. Cheni and Papa + Mama are hidden; their source data and assets remain available for future revisions. About me introduces Juan’s UPB background, 3D focus and complementary UX/UI, visual design and creative coding work.

Edit `content/projects.json`, then run `python tools/build.py`. Set `published: false` to remove a project from the generated website while preserving its source data and media. The generator updates project navigation and category filters to match the visible selection. Run `python tools/validate.py` before publishing.

GitHub Pages serves `main/docs`. Updates pushed to `main` trigger publication; the public website follows once GitHub Pages finishes deploying. Check the deployment before treating an update as public.

Cheni distinguishes the original concept from the current 3D version; new-version imagery must only be added when supplied. Do not run the older generator outside this repository.
