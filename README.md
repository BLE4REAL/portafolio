# BLE Portfolio

Portfolio of Juan Esteban Araujo Ortiz (BLE), built from the supplied 21-slide presentation. English content with two selected project pages and a personal About me section covering 3D art, UX/UI, visual design and creative coding. Original presentation media and the Aizawa study assets are preserved.

## Run locally

In the GitHub checkout, serve the docs folder using a static server, for example `python -m http.server 4174 --directory docs`, then open http://localhost:4174. A server is needed for the interactive models.

## Publish

GitHub Pages: repository Settings → Pages → Deploy from a branch → main → /docs → Save. The deployed website files are in docs/. No build service or account is required.

## Content

The original portfolio assets originate in BLE_Portfolio_Interactive_Final_v2.pptx. The Aizawa study and the Corner Café assembly animation were supplied separately. Credits are retained on each project page. Vapo's supplied model has no textures. Acting-scene assets and Mixamo base models are attributed as provided. Do not infer a license granting reuse of portfolio artwork.

## Dependencies

The local model-viewer 4.3.1 bundle is from @google/model-viewer (Apache-2.0). Fonts: Archivo Black (via Fontsource), Barlow Condensed and Manrope, from Google Fonts, redistributed under their original Open Font License. Fonts and scripts are hosted locally; no analytics, tracking or external font requests.


## Project reel

The home page projects the published selection into a carousel and a filmstrip with an animated project progress bar. Drag the large frame to switch projects. The filmstrip shows the active project’s images. Tap or swipe the strip to change views. Arrow keys follow focus. The central frame stays on the homepage. CHEST and CAFÉ open with muted assembly renders configured by `reel_video` in the project data. Each video advances to the next project when it ends. Selecting a photo stops the sequence. Use the play thumbnail to return to it. Project detail URLs remain available directly. The profile and contact email follow the reel. The reel respects reduced motion and uses original cover assets. Its templates live in `tools/build.py`, interactions in `docs/app.js` and styles in `docs/styles.css`.

## Current portfolio

The reel features Weathered Treasure Chest and Corner Café. About me introduces Juan’s UPB background, 3D focus and complementary UX/UI, visual design and creative coding work.

Edit `content/projects.json`, then run `python tools/build.py`. Set `published: false` to remove a project from the generated website while preserving its source data and media. The generator updates project navigation to match the visible selection. Run `python tools/validate.py` before publishing.

GitHub Pages serves `main/docs`. Updates pushed to `main` trigger publication; the public website follows once GitHub Pages finishes deploying. Check the deployment before treating an update as public.

Cheni distinguishes the original concept from the current 3D version; new-version imagery must only be added when supplied. Do not run the older generator outside this repository.
