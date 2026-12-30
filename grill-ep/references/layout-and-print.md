# Layout, fonts, images and print

## Page geometry
- US Letter = 8.5 × 11 in = 612 × 792 pt = 816 × 1056 CSS px. A4 = 595 × 842 pt = 794 × 1123 CSS px (96 dpi).
- 1 CSS px = 0.75 pt. So **10 pt = 13.33 px**, 11 pt = 14.67 px, 12 pt = 16 px. A 12 px label is only 9 pt and breaks A201.
- Keep text at least ~0.25 in (18 pt / 24 px) from every edge; home printers trim or shift 3–6 mm.

## Font system (consistency is what judges perceive as "professional")
- **At most 3 families**: one display face for titles, one body face, optionally one for numbers/data.
- A small type scale and nothing else, e.g. 10 / 11 / 12 / 14 / 18 / 28 / 40 pt.
  - Body: 11–12 pt. Captions, tags, axis labels: never below 10 pt.
  - Section headings and page titles: same size and weight on every page.
- Same color roles everywhere: one ink for body text, one accent for headings, one muted (but still ≥ 4.5:1 contrast) for captions.
- Do not shrink type to make content fit. Cut words, or move content to another page.

## Text that overlaps or gets clipped — common causes
- A heading inside a fixed-size pill/badge that wraps to a second line (e.g. "SOFTWARE TESTING & TUNING" spilling out under the
  pill onto the text below). Fix: shorten the words or let the box grow; never fix height on boxes holding text.
- `overflow: hidden` boxes cutting off the last line.
- Absolutely positioned labels on charts or photos colliding when text gets longer.
- Superscripts and page numbers placed over large display titles.
- Hidden leftovers in Canva/Slides/Figma: white text on white, or text under an image. They do not print but they are in the
  PDF, get read by screen readers and search, and show up if a judge selects text. Delete them.

## Images: print quality
Effective resolution = pixels ÷ printed inches.

| Effective dpi | Result in print |
|---|---|
| < 150 | Blurry / jagged — recapture or shrink the image |
| 150–220 | Soft; acceptable for photos, poor for CAD lines and text |
| ≥ 300 | Sharp |

So a CAD image printed 3 in wide needs ≥ 900 px wide (≥ 660 px at minimum). Full-width (7.5 in) needs ~2250 px.

### Getting sharp CAD images (Fusion 360)
- File → **Capture Image**: set width 2400–3000 px (or more), PNG, transparent background on, anti-aliasing on.
- Use Visual Style "Shaded with Visible Edges Only" for crisp edges; hide the grid, origin and sketches.
- Orthographic camera for diagrams; perspective for hero shots.
- For renders: Render workspace, final quality, export PNG at 3000 px+.
- Never screenshot the viewport and then enlarge it — that is where 276–575 px blurry images come from.
- Export as PNG for CAD (lines and flat colors); JPEG only for photos. Screenshots saved as JPEG blur the edges.
- Keep the original colors of CAD (don't recolor if the team wants its color scheme).

### Photos
- Use originals from the phone, not images copied from chat apps (they are compressed to ~1000–1600 px).
- Phone photos (3000–4000 px) are plenty; crop in the layout tool, not by re-saving a smaller copy.

## Images: clipping and cropping
- `object-fit: cover` (or a frame in Canva) crops whatever does not fit the box's shape. Check that heads, robots and
  key parts are not cut off. If cover hides > 30% of an image, use a box with the image's own aspect ratio, or `contain`.
- When a photo must show two things (e.g. two teams, before/after), make a collage at the right ratio instead of
  forcing one wide photo into a tall box.
- Stretched images (box aspect ≠ image aspect with `fill`) look amateur; never stretch.
- Images pushed past the page edge or under the footer get trimmed in print.

## File size (rule: under 15 MB)
- Downscale images to ~300 dpi at their printed size before export; anything more is wasted bytes.
- Export PDF with image compression "high quality" (JPEG ~85%) for photos; PNG for CAD diagrams.
- Check the final PDF size every time; one 8000 px photo can blow the budget.

## Print check before every event
1. Export the PDF exactly as judges receive it.
2. Run `scripts/ep_qa.py portfolio.pdf` (fonts, overlap, clipping, image dpi, file size, page count).
3. Print at 100% scale ("Actual size", not "Fit to page") on the printer you'll use, in color and in grayscale.
4. Read every page at arm's length: faint text, thin lines and dark-on-dark CAD disappear on paper — thicken lines and add
   contrast (e.g. a drop shadow or light background behind dark renders).
