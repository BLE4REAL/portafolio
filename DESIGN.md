---
name: BLE Portfolio
description: A 3D portfolio with diffuse red light, cream poster lettering and a numbered film reel
colors:
  red: "#ff243e"
  accent: "#ff5161"
  action: "#d90b2b"
  action-hover: "#e10d2e"
  white: "#ffffff"
  text: "#fff5e6"
  muted: "#cebcba"
  bg: "#10090b"
  surface: "#211014"
  ink: "#0b0709"
  line: "#55333a"
typography:
  display:
    fontFamily: "Archivo Black, sans-serif"
    fontSize: "clamp(54px, calc(var(--width) * .126), 136px)"
    fontWeight: 400
    lineHeight: 0.94
    letterSpacing: "-.04em"
  headline:
    fontFamily: "Archivo Black, sans-serif"
    fontSize: "clamp(2.2rem, 4vw, 4rem)"
    fontWeight: 400
    lineHeight: 1.02
    letterSpacing: "-.04em"
  title:
    fontFamily: "Archivo Black, sans-serif"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: "-.03em"
  body:
    fontFamily: "Manrope, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Manrope, sans-serif"
    fontSize: "15px"
    fontWeight: 700
  number:
    fontFamily: "Barlow Condensed, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1
rounded:
  sharp: "0"
  control: "4px"
  action: "6px"
  frame: "12px"
  contact: "30px"
  circle: "50%"
spacing:
  compact: "8px"
  strip-gap: "12px"
  caption: "16px"
  inset: "24px"
  gutter: "32px"
  section-heading: "40px"
  gallery-row: "64px"
components:
  frame:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.text}"
    rounded: "{rounded.frame}"
  frame-title:
    textColor: "{colors.text}"
    typography: "{typography.display}"
  button-primary:
    backgroundColor: "{colors.action}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.action}"
    height: "clamp(44px, 5.7vh, 54px)"
    padding: "0 21px"
  button-primary-hover:
    backgroundColor: "{colors.action-hover}"
    textColor: "{colors.white}"
  reel-step:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.text}"
    rounded: "{rounded.circle}"
    width: "clamp(48px, 4.2vw, 72px)"
    padding: "0"
  thumb-number-active:
    backgroundColor: "{colors.red}"
    textColor: "{colors.ink}"
    typography: "{typography.number}"
    padding: "5px 11px 6px 8px"
  navigation:
    textColor: "{colors.text}"
    typography: "{typography.label}"
  navigation-contact:
    textColor: "{colors.text}"
    rounded: "{rounded.contact}"
    padding: "0 20px"
  filter:
    backgroundColor: "transparent"
    textColor: "{colors.muted}"
    padding: "10px 0"
  filter-active:
    backgroundColor: "transparent"
    textColor: "{colors.text}"
    padding: "10px 0"
  project-image:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.sharp}"
  button-model:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "13px 24px"
  button-close:
    backgroundColor: "transparent"
    textColor: "{colors.text}"
    rounded: "{rounded.control}"
    padding: "8px 14px"
---

# BLE Portfolio

## Overview

**Creative North Star: "Red Film Reel"**

BLE presents each 3D project as a frame of film. Diffuse red light falls across a dark grid with fine grain. A strip of checker tape and a pair of drawn highlights mark the corners of the featured render.

Cream poster lettering leans forward over the image. The numbered strip gives visitors a way to browse by sight. In the catalog and case studies, the lettering and red details continue while the artwork, process notes and credits take more space.

**Key characteristics**

- Diffuse red light on dark film stock.
- Cream display type with crisp offset shadows.
- A centered frame with angled neighbors and numbered thumbnails.
- Original artwork colors and readable, upright captions.

## Colors

### Primary

Signal red marks the current thumbnail, navigation stroke, checker tape and star motifs. Rose red carries links, hover text, the active filter line and the model loader. Crimson pairs with white on the project action. The brighter hover crimson also fills the circular arrows and Contact link on fine pointers.

### Neutral

Cream carries titles, reading text and focus outlines. Dusty pink carries metadata. Near-black burgundy forms the page, with wine behind contact details and project images. Ink grounds media and arrow controls. Thin wine-colored rules divide credits and pagination.

**The Artwork Color Rule.** Keep the red lighting on the surrounding stock. Preserve the original colors in the full artwork view.

## Typography

Use locally hosted Archivo Black at its regular weight for the BLE mark, headings and project names. Reel titles use uppercase letters, a −4° rotation and a −10° skew. Their size follows the frame width (`--width`). Long names use 6.2% of that width and a looser line height of 1.02. On phones, short titles use `clamp(56px, 17vw, 90px)` and long ones use `clamp(22px, 7.15vw, 43px)`.

Section and case headings lean by −6°. Catalog titles stay upright and shrink to 17px on small phones. Use Manrope for body copy, navigation, actions and credits. Keep project introductions within 58ch and captions within 65ch. Barlow Condensed sets the thumbnail numbers and the tabular reel counter.

## Layout

The masthead and strip share a centered width of `min(88vw, 1480px)`. The stage is 1.85 times as wide as it is tall. Its width is `min(65vw, max(48vw, 101svh), 1150px)`. Place copy 6% from the left and 9% above the bottom. At desktop aspect ratios of 5:3 or wider, tighten vertical gaps and widen the thumbnails to 2.2:1.

- At 980px and below, hide the brand subtitle, set the stage to 74vw and narrow the strip gaps.
- At 700px and below, use a 90vw masthead and an 83vw portrait stage with a 0.83 aspect ratio and 560px height limit. The image usually fills the top 76%. Anchor copy 8% from the left and 6% above the bottom. Let the strip scroll to the screen edges with 5vw insets.

The catalog uses twelve columns with 32px gutters and 64px row gaps. Selected work spans four columns per item. Studies and filtered results span six. Case galleries use two columns with a full-width opening image, except in process galleries. At 900px the profile and case overview gaps tighten. At 600px the catalog, profile, process notes and galleries stack with 24px page insets. Model viewers shrink from 580px to 400px tall.

## Elevation & Depth

Two red pools of light enter from opposite edges behind a 54px grid and grain. The center frame casts a soft shadow. Its neighbors pivot 32° around their inner edges, compress vertically to 80% and rest at 72% opacity. A gradient darkens the title area and deepens toward the bottom on phones.

The title has sharp red and dark offsets. Section headings use a single red offset. Catalog images sit flat. The modal dims the page behind it to keep the entire artwork visible.

## Shapes

Use rounded frames on the reel, smaller corners on thumbnails and square edges in the catalog and lightbox. Circular arrows overlap the stage edges. The desktop Contact outline forms a capsule. Torn checker tape, clipped number tabs and uneven strokes give the reel its printed character.

## Components

### Navigation and focus

Underline the active section with a short angled red stroke. On phones, keep the four links in one row and replace the Contact outline with a red arrow. Keyboard focus uses a 3px cream outline with a 4px offset. The center frame uses 6px and thumbnails use white at zero offset.

### Reel and filmstrip

The center frame is one project link, including the View project label and diagonal arrow. Selecting a neighbor brings it to the center. Support horizontal dragging, arrow buttons, keyboard arrows and numbered thumbnails. Keep vertical page scrolling and pinch zoom available. Arrow buttons measure 44px on phones.

Update the counter and pressed thumbnail together. The active thumbnail has a 3px inset red outline, full image opacity and a red number tab. The strip has perforations along both edges. Frame transforms take 420ms and the dragging track settles over 340ms. Reduced motion removes transitions, smooth scrolling and drag displacement.

### Catalog and inspection

Filters use muted text, a cream selected label and a rose underline. Project images zoom to 1.035 on hover unless reduced motion is requested. The title changes to rose. Keep studies and portrait artwork contained.

Use a native dialog for enlarged images with a bordered Close image button. Keep native video controls. Load interactive models from their poster button on demand, with visible progress and an error fallback.

## Do's and Don'ts

- **Do** check long titles and the project link at both portrait and landscape sizes.
- **Do** keep the selected thumbnail, counter and visible frame in sync.
- **Do** preserve the original artwork, captions and credits.
- **Don't** apply the poster skew to reading text or metadata.
- **Don't** carry the reel shadow into the catalog.
- **Don't** require dragging or motion to reach a project.
