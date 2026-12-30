#!/usr/bin/env python3
"""
ep_qa.py - print-readiness checker for FTC engineering portfolios.

Checks a portfolio PDF (the file judges actually receive) or HTML pages for:
  * page count, page size, file size (FTC rule A201: cover + 15 pages, Letter/A4, < 15 MB)
  * font consistency (families, sizes) and text below the minimum size (rule: >= 10 pt)
  * text running off the page or into the margin
  * text overlapping other text
  * text clipped by / spilling out of its box (HTML only)
  * low-contrast text (HTML only)
  * image print quality (effective DPI at printed size)
  * images cut off by the page edge, a clipping box, or heavy object-fit cropping (HTML)
  * broken images (HTML)

Usage:
  python3 ep_qa.py portfolio.pdf
  python3 ep_qa.py pages/*.html --shots out/      # also saves a PNG of each page
  python3 ep_qa.py portfolio.pdf --json report.json

Exit code 1 if any FAIL was found, else 0.
Needs: pymupdf (pip install pymupdf) for PDFs; playwright + chromium for HTML.
"""
import argparse, json, os, sys, math, glob
from collections import Counter

FAIL, WARN, INFO = "FAIL", "WARN", "INFO"

# ---------------------------------------------------------------- thresholds
MIN_PT = 10.0            # FTC rule minimum
BODY_PT_RECOMMENDED = 11.0
DPI_FAIL, DPI_WARN = 150, 220   # effective print resolution of images
MAX_FAMILIES = 3          # display + body + mono is plenty
MAX_SIZES = 9             # more distinct sizes than this reads as inconsistent
MARGIN_PT = 12            # text closer than this to the page edge is risky to print
CROP_WARN = 0.30          # object-fit: cover hiding > 30% of an image
MAX_MB = 15.0


def add(issues, level, page, kind, msg):
    issues.append({"level": level, "page": page, "kind": kind, "msg": msg})


# =================================================================== PDF mode
def check_pdf(path, issues, stats):
    try:
        import pymupdf as fitz
    except ImportError:
        import fitz  # older name
    doc = fitz.open(path)
    mb = os.path.getsize(path) / 1e6
    stats["file_mb"] = round(mb, 2)
    stats["pages"] = doc.page_count
    if mb >= MAX_MB:
        add(issues, FAIL, "-", "file", f"File is {mb:.1f} MB; the rule limit is under {MAX_MB:.0f} MB. Downscale/compress images.")
    elif mb >= MAX_MB * 0.8:
        add(issues, WARN, "-", "file", f"File is {mb:.1f} MB, close to the {MAX_MB:.0f} MB limit.")
    if doc.page_count > 16:
        add(issues, FAIL, "-", "pages", f"{doc.page_count} pages: rule allows 1 cover + 15 content pages; pages past 15 are not judged.")

    fam_count, size_count = Counter(), Counter()
    for pno in range(doc.page_count):
        page = doc[pno]
        pg = pno + 1
        W, H = page.rect.width, page.rect.height
        letter = abs(W - 612) < 6 and abs(H - 792) < 6
        a4 = abs(W - 595) < 6 and abs(H - 842) < 6
        if not (letter or a4):
            add(issues, WARN, pg, "page-size", f"Page is {W:.0f}x{H:.0f} pt, not US Letter (612x792) or A4 (595x842).")

        spans = []
        d = page.get_text("rawdict")
        for b in d["blocks"]:
            for li, line in enumerate(b.get("lines", [])):
                for s in line["spans"]:
                    t = "".join(c["c"] for c in s["chars"]).strip()
                    if not t:
                        continue
                    fam = s["font"].split("+")[-1].split("-")[0]
                    size = round(s["size"], 1)
                    fam_count[fam] += len(t)
                    size_count[size] += len(t)
                    # tight glyph boxes (cap-height band around the baseline) for real overlap tests
                    glyphs = [fitz.Rect(c["bbox"][0], c["origin"][1] - 0.68 * s["size"], c["bbox"][2], c["origin"][1] + 0.12 * s["size"])
                              for c in s["chars"] if c["c"].strip()]
                    spans.append((fitz.Rect(s["bbox"]), t, size, id(line), s.get("color", 0), glyphs))
                    if size < MIN_PT - 0.05:
                        add(issues, FAIL, pg, "font-size", f"{size} pt text (rule min {MIN_PT:.0f} pt): \"{t[:40]}\"")
                    r = fitz.Rect(s["bbox"])
                    if r.x1 > W + 1 or r.y1 > H + 1 or r.x0 < -1 or r.y0 < -1:
                        add(issues, FAIL, pg, "off-page", f"Text runs off the page: \"{t[:40]}\"")
                    elif r.x0 < MARGIN_PT or r.y0 < MARGIN_PT or r.x1 > W - MARGIN_PT or r.y1 > H - MARGIN_PT:
                        add(issues, WARN, pg, "margin", f"Text within {MARGIN_PT} pt of the edge (printers may trim it): \"{t[:40]}\"")
        # text-on-text overlap (different lines only). PDFs exported from design tools often keep
        # hidden text under images/shapes, so only count spans whose color actually shows on the page.
        # Paint order: text that a later image or filled shape completely covers is not printed.
        try:
            log = page.get_bboxlog()
            covers = [(k, fitz.Rect(e[1])) for k, e in enumerate(log) if e[0] in ("fill-image", "fill-shade", "fill-path")]
            trace = {}
            for tr in page.get_texttrace():
                trace.setdefault(round(tr["bbox"][0]), []).append(tr)
        except Exception:
            log, covers, trace = None, [], {}
        pix = background(path, pno, fitz)
        def blends_in(rect, color):
            # text drawn in the same color as what is behind it (e.g. white on white) cannot be seen;
            # compare against the page rendered with all text removed
            cr, cg, cb = (color >> 16) & 255, (color >> 8) & 255, color & 255
            x0, y0 = max(0, int(rect.x0)), max(0, int(rect.y0))
            x1, y1 = min(pix.width, int(rect.x1) + 1), min(pix.height, int(rect.y1) + 1)
            tot = diff = 0
            for yy in range(y0, y1):
                for xx in range(x0, x1):
                    r, g, b = pix.pixel(xx, yy)[:3]
                    tot += 1
                    diff += abs(r - cr) + abs(g - cg) + abs(b - cb) > 120
            return tot > 0 and diff / tot < 0.15
        def visible(rect, color):
            if blends_in(rect, color):
                return False
            if not log:
                return True
            seq = None
            for tr in trace.get(round(rect.x0), []):
                if abs(tr["bbox"][1] - rect.y0) < 20 or fitz.Rect(tr["bbox"]).intersects(rect):
                    seq = tr["seqno"]; break
            if seq is None:
                return True
            area = rect.get_area() or 1
            return not any(k > seq and (r & rect).get_area() > 0.9 * area for k, r in covers)
        vis_cache, seen, hidden, n_over = {}, set(), set(), 0
        def is_vis(k):
            if k not in vis_cache:
                vis_cache[k] = visible(spans[k][0], spans[k][4])
            return vis_cache[k]
        for i in range(len(spans)):
            ri, ti, si, li, ci, gi = spans[i]
            for j in range(i + 1, len(spans)):
                rj, tj, sj, lj, cj, gj = spans[j]
                if li == lj:
                    continue
                x = min(ri.x1, rj.x1) - max(ri.x0, rj.x0)
                y = min(ri.y1, rj.y1) - max(ri.y0, rj.y0)
                # line boxes include leading; require real glyph-height overlap
                if x > 2 and y > 0.35 * min(si, sj) and any(
                        min(a.x1, b.x1) - max(a.x0, b.x0) > 1 and min(a.y1, b.y1) - max(a.y0, b.y0) > 1
                        for a in gi if a.intersects(rj) for b in gj):
                    vi, vj = is_vis(i), is_vis(j)
                    if not (vi and vj):
                        for k, v in ((i, vi), (j, vj)):
                            if not v:
                                hidden.add(spans[k][1][:30])
                        continue
                    key = (ti[:20], tj[:20])
                    if key in seen:
                        continue
                    seen.add(key)
                    n_over += 1
                    if n_over <= 12:
                        add(issues, FAIL, pg, "overlap", f"Text overlaps text: \"{ti[:30]}\" x \"{tj[:30]}\"")
        if n_over > 12:
            add(issues, FAIL, pg, "overlap", f"...and {n_over - 12} more overlapping text pairs on this page.")
        if hidden:
            add(issues, INFO, pg, "hidden-text", f"{len(hidden)} hidden text pieces sit under other objects (not printed; e.g. \"{sorted(hidden)[0]}\"). Delete leftover layers in the design file.")
        # images
        for info in page.get_image_info(xrefs=True):
            bb = fitz.Rect(info["bbox"])
            if bb.width < 20 or bb.height < 20:
                continue  # icons/dots
            w_px, h_px = info.get("width", 0), info.get("height", 0)
            dpi = min(w_px / (bb.width / 72.0), h_px / (bb.height / 72.0)) if bb.width and bb.height else 0
            vis = bb & page.rect
            bg = (not vis.is_empty) and vis.get_area() > 0.5 * page.rect.get_area()
            label = f"{'background ' if bg else ''}image {w_px}x{h_px}px shown {bb.width/72:.1f}x{bb.height/72:.1f} in"
            if dpi < DPI_FAIL:
                add(issues, WARN if bg else FAIL, pg, "image-dpi", f"{label} = {dpi:.0f} dpi: will print blurry (need {DPI_WARN}+, ideally 300).")
            elif dpi < DPI_WARN:
                add(issues, WARN, pg, "image-dpi", f"{label} = {dpi:.0f} dpi: soft in print; recapture larger if it matters.")
            if not bg and (vis.is_empty or vis.get_area() < bb.get_area() * 0.98):
                add(issues, WARN, pg, "image-clip", f"{label} is partly off the page.")
    stats["font_families"] = dict(fam_count.most_common())
    stats["font_sizes_pt"] = dict(sorted(size_count.items()))
    font_summary(issues, fam_count, size_count)


_bg_doc = {}
def background(path, pno, fitz):
    """The page rendered at 72 dpi with every piece of text removed."""
    if path not in _bg_doc:
        _bg_doc[path] = fitz.open(path)
    pg = _bg_doc[path][pno]
    for b in pg.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            for sp in line["spans"]:
                pg.add_redact_annot(sp["bbox"])
    try:
        pg.apply_redactions(images=0, graphics=0, text=0)  # remove text only, keep images and shapes
    except TypeError:
        pg.apply_redactions(images=0)
    return pg.get_pixmap(dpi=72)


def font_summary(issues, fam_count, size_count):
    total = sum(fam_count.values()) or 1
    fams = [f for f, c in fam_count.items() if c / total > 0.01]
    if len(fams) > MAX_FAMILIES:
        add(issues, WARN, "-", "fonts", f"{len(fams)} font families in use ({', '.join(fams)}); keep to {MAX_FAMILIES} (display, body, numbers).")
    sizes = [s for s, c in size_count.items() if c / (sum(size_count.values()) or 1) > 0.005]
    if len(sizes) > MAX_SIZES:
        add(issues, WARN, "-", "fonts", f"{len(sizes)} different text sizes ({', '.join(map(str, sorted(sizes)))}); a tidy type scale uses ~5-8.")
    if size_count:
        body = max(size_count.items(), key=lambda kv: kv[1])[0]
        if body < BODY_PT_RECOMMENDED - 0.05:
            add(issues, WARN, "-", "fonts", f"Most common text size is {body} pt; {BODY_PT_RECOMMENDED:.0f} pt+ reads better in print.")


# ================================================================== HTML mode
JS = r"""
(opts) => {
  const out = {issues: [], fams: {}, sizes: {}};
  const add = (level, kind, msg) => out.issues.push({level, kind, msg});
  // ---- find the page element
  let pg = null;
  if (opts.selector) pg = document.querySelector(opts.selector);
  if (!pg) {
    const cands = [...document.querySelectorAll('body *')].filter(e => {
      const r = e.getBoundingClientRect(); if (r.width < 500) return false;
      const a = r.height / r.width; return Math.abs(a - 1.414) < 0.03 || Math.abs(a - 1.294) < 0.03;
    });
    pg = cands[0] || document.body;
  }
  const P = pg.getBoundingClientRect();
  const pt = px => px * 0.75 * (opts.pageWidthPx / P.width);   // CSS px on a 96-dpi page
  const inch = px => px / 96 * (opts.pageWidthPx / P.width);
  const short = s => s.replace(/\s+/g, ' ').trim().slice(0, 40);
  const transparent = c => c === 'rgba(0, 0, 0, 0)' || c === 'transparent';
  const boxed = cs => !transparent(cs.backgroundColor) || parseFloat(cs.borderTopWidth) > 0 || parseFloat(cs.borderBottomWidth) > 0 || cs.overflow !== 'visible' || cs.backgroundImage !== 'none';
  // ---- text runs
  const runs = [];
  const tw = document.createTreeWalker(pg, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = tw.nextNode())) {
    if (!n.textContent.trim()) continue;
    const e = n.parentElement, cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) === 0) continue;
    if (e.closest('svg')) { /* svg text: size via font-size attr */ }
    const fam = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();
    const size = Math.round(pt(parseFloat(cs.fontSize)) * 10) / 10;
    const len = n.textContent.trim().length;
    out.fams[fam] = (out.fams[fam] || 0) + len;
    out.sizes[size] = (out.sizes[size] || 0) + len;
    if (size < opts.minPt - 0.05) add('FAIL', 'font-size', `${size} pt text (rule min ${opts.minPt} pt): "${short(n.textContent)}"`);
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) { if (r.width >= 1 && r.height >= 1) runs.push({e, t: short(n.textContent), r, cs}); }
  }
  // ---- off page / margin
  const m = opts.marginPt / 0.75 * (P.width / opts.pageWidthPx);
  const flagged = new Set();
  for (const a of runs) {
    const r = a.r;
    if (r.right > P.right + 1 || r.bottom > P.bottom + 1 || r.left < P.left - 1 || r.top < P.top - 1) add('FAIL', 'off-page', `Text runs off the page: "${a.t}"`);
    else if (r.left < P.left + m || r.right > P.right - m || r.bottom > P.bottom - m || r.top < P.top + m) { if (!flagged.has(a.t)) { flagged.add(a.t); add('WARN', 'margin', `Text within ${opts.marginPt} pt of the page edge: "${a.t}"`); } }
  }
  // ---- text spilling out of its box (nearest boxed ancestor)
  const spill = new Set();
  for (const a of runs) {
    let e = a.e;
    while (e && e !== pg) {
      const cs = getComputedStyle(e);
      if (boxed(cs)) {
        if (cs.overflow !== 'visible') break;   // hidden overflow is reported as text-clipped
        const b = e.getBoundingClientRect();
        const over = Math.max(a.r.bottom - b.bottom, a.r.right - b.right, b.left - a.r.left, (b.top - a.r.top) - 3);
        if (over > 1.5 && !spill.has(a.t)) { spill.add(a.t); add('FAIL', 'text-spill', `Text spills ${Math.round(over)} px out of its box: "${a.t}"`); }
        break;
      }
      e = e.parentElement;
    }
  }
  // ---- clipped content (overflow hidden with more content than room)
  for (const e of pg.querySelectorAll('*')) {
    const cs = getComputedStyle(e);
    if (cs.overflow === 'visible' && cs.overflowX === 'visible' && cs.overflowY === 'visible') continue;
    if (!e.innerText || !e.innerText.trim()) continue;
    if (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2)
      add('FAIL', 'text-clipped', `Box hides ${Math.max(e.scrollHeight - e.clientHeight, e.scrollWidth - e.clientWidth)} px of its text: "${short(e.innerText)}"`);
  }
  // ---- text overlapping text
  const seen = new Set();
  for (let i = 0; i < runs.length; i++) for (let j = i + 1; j < runs.length; j++) {
    const A = runs[i], B = runs[j];
    if (A.e === B.e || A.e.contains(B.e) || B.e.contains(A.e)) continue;
    const x = Math.min(A.r.right, B.r.right) - Math.max(A.r.left, B.r.left);
    const y = Math.min(A.r.bottom, B.r.bottom) - Math.max(A.r.top, B.r.top);
    const h = Math.min(A.r.height, B.r.height);
    if (x > 2 && y > 0.35 * h) { const k = A.t + '|' + B.t; if (!seen.has(k)) { seen.add(k); add('FAIL', 'overlap', `Text overlaps text: "${A.t}" x "${B.t}"`); } }
  }
  // ---- contrast
  const lum = c => { const v = c.match(/[\d.]+/g).slice(0, 3).map(x => { x = x / 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const bgOf = e => { while (e) { const cs = getComputedStyle(e); if (cs.backgroundImage !== 'none') return null; if (!transparent(cs.backgroundColor)) return cs.backgroundColor; e = e.parentElement; } return 'rgb(255, 255, 255)'; };
  const lowc = new Set();
  for (const a of runs) {
    const bg = bgOf(a.e); if (!bg) continue;
    const L1 = lum(a.cs.color), L2 = lum(bg); const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const large = pt(parseFloat(a.cs.fontSize)) >= 14 && parseInt(a.cs.fontWeight) >= 600 || pt(parseFloat(a.cs.fontSize)) >= 18;
    const need = large ? 3 : 4.5;
    const op = parseFloat(a.cs.opacity);
    if ((ratio < need || op < 0.7) && !lowc.has(a.t)) { lowc.add(a.t); add('WARN', 'contrast', `Low contrast ${ratio.toFixed(1)}:1${op < 0.7 ? ' (faded opacity ' + op + ')' : ''} - may disappear in print: "${a.t}"`); }
  }
  // ---- images
  for (const img of pg.querySelectorAll('img')) {
    const r = img.getBoundingClientRect(); if (r.width < 15 || r.height < 15) continue;
    const name = (img.getAttribute('alt') || img.src.split('/').pop()).slice(0, 40);
    if (!img.complete || img.naturalWidth === 0) { add('FAIL', 'image-broken', `Image did not load: ${name}`); continue; }
    const cs = getComputedStyle(img), nw = img.naturalWidth, nh = img.naturalHeight;
    const boxA = r.width / r.height, imgA = nw / nh;
    let drawW = r.width, drawH = r.height, visibleFrac = 1;
    if (cs.objectFit === 'contain' || cs.objectFit === 'scale-down') { if (imgA > boxA) drawH = r.width / imgA; else drawW = r.height * imgA; }
    else if (cs.objectFit === 'cover') { visibleFrac = imgA > boxA ? boxA / imgA : imgA / boxA; if (imgA > boxA) drawW = r.height * imgA; else drawH = r.width / imgA; }
    else if (cs.objectFit === 'fill' && Math.abs(boxA - imgA) / imgA > 0.05) add('WARN', 'image-stretch', `Image is stretched ${Math.round(Math.abs(boxA / imgA - 1) * 100)}%: ${name}`);
    const dpi = Math.min(nw / inch(drawW), nh / inch(drawH));
    const lab = `${name} (${nw}x${nh}px at ${inch(r.width).toFixed(1)}x${inch(r.height).toFixed(1)} in)`;
    if (dpi < opts.dpiFail) add('FAIL', 'image-dpi', `${lab} = ${Math.round(dpi)} dpi: will print blurry (need ${opts.dpiWarn}+, ideally 300).`);
    else if (dpi < opts.dpiWarn) add('WARN', 'image-dpi', `${lab} = ${Math.round(dpi)} dpi: soft in print.`);
    if (1 - visibleFrac > opts.cropWarn) add('WARN', 'image-crop', `${lab}: cropping hides ${Math.round((1 - visibleFrac) * 100)}% of the picture (object-fit: cover, position ${cs.objectPosition}). Check faces/key parts are visible.`);
    // clipped by page or an overflow-hidden ancestor
    let e = img.parentElement, clipBox = P;
    while (e && e !== pg) { const c2 = getComputedStyle(e); if (c2.overflow !== 'visible') { clipBox = e.getBoundingClientRect(); break; } e = e.parentElement; }
    const vx = Math.min(r.right, clipBox.right) - Math.max(r.left, clipBox.left), vy = Math.min(r.bottom, clipBox.bottom) - Math.max(r.top, clipBox.top);
    const vis = Math.max(0, vx) * Math.max(0, vy) / (r.width * r.height);
    if (vis < 0.97) add('WARN', 'image-clip', `${lab}: ${Math.round((1 - vis) * 100)}% of the image box is cut off by ${clipBox === P ? 'the page edge' : 'its container'}.`);
  }
  return out;
}
"""


def check_html(files, issues, stats, shots, selector, page_w):
    from playwright.sync_api import sync_playwright
    fam_count, size_count = Counter(), Counter()
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pgx = br.new_page(viewport={"width": max(page_w + 40, 900), "height": 1400}, device_scale_factor=1)
        for i, f in enumerate(files, 1):
            label = os.path.basename(f)
            pgx.goto("file://" + os.path.abspath(f))
            pgx.wait_for_load_state("networkidle")
            pgx.wait_for_timeout(400)
            res = pgx.evaluate(JS, {"selector": selector, "pageWidthPx": page_w, "minPt": MIN_PT, "marginPt": MARGIN_PT,
                                    "dpiFail": DPI_FAIL, "dpiWarn": DPI_WARN, "cropWarn": CROP_WARN})
            for it in res["issues"]:
                add(issues, it["level"], label, it["kind"], it["msg"])
            for k, v in res["fams"].items():
                fam_count[k] += v
            for k, v in res["sizes"].items():
                size_count[float(k)] += v
            if shots:
                os.makedirs(shots, exist_ok=True)
                pgx.screenshot(path=os.path.join(shots, os.path.splitext(label)[0] + ".png"), full_page=True)
        br.close()
    stats["pages"] = len(files)
    stats["font_families"] = dict(fam_count.most_common())
    stats["font_sizes_pt"] = dict(sorted(size_count.items()))
    font_summary(issues, fam_count, size_count)


# ======================================================================= main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="portfolio .pdf, or .html files / a folder of them")
    ap.add_argument("--json", help="also write the report as JSON here")
    ap.add_argument("--shots", help="HTML mode: save a PNG of each page into this folder")
    ap.add_argument("--selector", help="HTML mode: CSS selector of the page element (auto-detects an A4/Letter-shaped box)")
    ap.add_argument("--page-width-px", type=int, default=794, help="HTML mode: page width in CSS px (A4 = 794, Letter = 816)")
    a = ap.parse_args()

    files = []
    for x in a.inputs:
        files += sorted(glob.glob(os.path.join(x, "*.html"))) if os.path.isdir(x) else [x]
    issues, stats = [], {}
    pdfs = [f for f in files if f.lower().endswith(".pdf")]
    htmls = [f for f in files if f.lower().endswith((".html", ".htm"))]
    for p in pdfs:
        check_pdf(p, issues, stats)
    if htmls:
        check_html(htmls, issues, stats, a.shots, a.selector, a.page_width_px)

    order = {FAIL: 0, WARN: 1, INFO: 2}
    issues.sort(key=lambda i: (order[i["level"]], str(i["page"]), i["kind"]))
    nf = sum(i["level"] == FAIL for i in issues); nw = sum(i["level"] == WARN for i in issues)
    print(f"# Portfolio QA: {nf} FAIL, {nw} WARN")
    for k, v in stats.items():
        print(f"- {k}: {v}")
    print()
    for i in issues:
        print(f"[{i['level']}] p.{i['page']} {i['kind']}: {i['msg']}")
    if a.json:
        with open(a.json, "w") as fh:
            json.dump({"stats": stats, "issues": issues}, fh, indent=2)
    sys.exit(1 if nf else 0)


if __name__ == "__main__":
    main()
