HTML_TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>if (window.parent !== window) document.documentElement.classList.add('embedded');</script>
<title>__TITLE__ | Chun-Hao To</title>
<meta name="description" content="Explore __TITLE__ data on an interactive sky map. Select Roman Space Telescope exposures by program, date, or filter." />
<meta name="author" content="Chun-Hao To" />
<style>
/* == site styling (embed_patch.py) == */
/* Styled to match the Roman Commissioning page (chunhaoto.com). */
:root { --ink:#1d1d1f; --ink2:#6e6e73; --ink3:#86868b; --line:#e5e5ea; --fill:#f5f5f7;
        --blue:#0071e3; --blue-soft:rgba(0,113,227,.10); --red:#d70015; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { height: 100%; }
body { font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", Arial, sans-serif;
       background: #fff; color: var(--ink); -webkit-font-smoothing: antialiased;
       display: flex; flex-direction: column; overflow: hidden; }
#header, #filters-bar, #info-bar, #timeline-wrap { flex-shrink: 0; }

#header { padding: 16px 22px; background: #fff; border-bottom: 1px solid var(--line);
          display: flex; align-items: center; gap: 12px 22px; flex-wrap: wrap; }
#header h1 { font-size: 20px; font-weight: 600; letter-spacing: -.01em; color: var(--ink); white-space: nowrap; }
.ctrl { display: flex; align-items: center; gap: 8px; font-size: 14px; }
.ctrl label { color: var(--ink2); }
.ctrl input[type=checkbox] { accent-color: var(--blue); }

/* Selects and date inputs: rounded grey fields */
.ctrl select, .ctrl input[type=datetime-local] {
  -webkit-appearance: none; appearance: none; background-color: var(--fill); color: var(--ink);
  border: 1px solid transparent; border-radius: 10px; font-size: 14px; font-family: inherit;
  padding: 7px 12px; transition: border-color .15s, box-shadow .15s; }
.ctrl select { max-width: 360px; padding-right: 30px; cursor: pointer;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M1 1l4 4 4-4' fill='none' stroke='%236e6e73' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
  background-repeat: no-repeat; background-position: right 11px center; }
.ctrl select:hover, .ctrl input[type=datetime-local]:hover { background-color: #ececf0; }
.ctrl select:focus, .ctrl input:focus, .filter-row select:focus, .filter-row input:focus {
  outline: none; border-color: var(--blue); box-shadow: 0 0 0 3px rgba(0,113,227,.18); }

/* Buttons: soft blue pills; solid blue for the main action */
.ctrl button { background: var(--blue-soft); color: #0066cc; border: none; border-radius: 999px;
               padding: 7px 15px; cursor: pointer; font-size: 14px; font-weight: 500; font-family: inherit;
               transition: background .15s, color .15s; }
.ctrl button:hover { background: rgba(0,113,227,.16); }
#zoom-sel-btn { background: var(--blue); color: #fff; }
#zoom-sel-btn:hover { background: #0077ed; }

/* Overlay toggles as chips: dark = shown, grey = hidden */
.ctrl button.overlay-on  { background: var(--ink); color: #fff; }
.ctrl button.overlay-on:hover { background: #3a3a3c; }
.ctrl button.overlay-off { background: var(--fill); color: var(--ink3); }
.ctrl button.overlay-off:hover { background: #e8e8ed; }
.ctrl button.survey-btn.overlay-on  { background:#fff; color:var(--ink); border:1.5px solid var(--c); padding:5.5px 13.5px; }
.ctrl button.survey-btn.overlay-on:hover  { background:var(--fill); }
.ctrl button.survey-btn.overlay-off { background:var(--fill); color:var(--ink3); border:1.5px solid transparent; padding:5.5px 13.5px; }
.ctrl button.survey-btn.overlay-off:hover { background:#e8e8ed; }
.ctrl button.survey-btn span { border-radius: 2px; }
#toggle-filters-btn { background: var(--fill); color: var(--ink); }
#toggle-filters-btn:hover { background: #e8e8ed; }
#toggle-filters-btn.off { color: var(--ink3); }
#clear-all-btn { background: transparent; color: var(--red); box-shadow: inset 0 0 0 1px rgba(215,0,21,.28); }
#clear-all-btn:hover { background: rgba(215,0,21,.06); }

#filters-bar { padding:10px 22px; background:#fff; border-bottom:1px solid var(--line);
               display:none; flex-wrap:wrap; gap:8px; align-items:center; }
#info-bar { padding:9px 22px; background:var(--fill); color:var(--ink2); font-size:13.5px; display:flex;
            gap:20px; border-bottom:1px solid var(--line); flex-wrap:nowrap; white-space:nowrap; overflow:hidden; }
/* Fixed-width numbers so updates (e.g. the cursor readout) never change the layout */
#info-bar b { display:inline-block; text-align:left; font-variant-numeric:tabular-nums; color:var(--ink); font-weight:600; }
#n-cells, #n-exp { min-width:6ch; } #area { min-width:5ch; } #zoom-level { min-width:6ch; } #cursor-pos { min-width:17ch; }
#hint { color:var(--ink3); flex:1 1 0; min-width:0; overflow:hidden; text-overflow:ellipsis; }
#sel-info { flex-shrink:0; color:var(--red); font-weight:600; }
#timeline-wrap { padding:4px 22px 0; background:#fff; border-bottom:1px solid var(--line); display:flex; align-items:center; gap:10px; }
#tl-caption { font-size:12px; color:var(--ink2); line-height:1.25; width:205px; flex-shrink:0; }
#timeline { display:block; flex:1; min-width:0; height:62px; cursor:crosshair; }

#map-container { position:relative; width:100%; flex:1; min-height:0; background:#fff; }
svg { display:block; width:100%; height:100%; background:#fff; cursor:grab; user-select:none; }
svg.dragging { cursor:grabbing; }
.graticule { fill:none; stroke:#ccc; stroke-width:0.6; vector-effect:non-scaling-stroke; }
.grat-mid  { stroke:#ddd; }
.grat-fine { stroke:#eee; }
.outline   { fill:none; stroke:#999; stroke-width:1.2; vector-effect:non-scaling-stroke; }
.cell      { stroke:none; cursor:pointer; }
.cell:hover       { stroke:#000; stroke-width:1.5; vector-effect:non-scaling-stroke; }
.cell.highlighted { stroke:#d32f2f; stroke-width:1.5; vector-effect:non-scaling-stroke; }
.overlay   { fill:none; vector-effect:non-scaling-stroke; pointer-events:none; }
.marker    { fill:rgba(211,47,47,0.12); stroke:#d32f2f; stroke-width:1.2;
             vector-effect:non-scaling-stroke; cursor:pointer; }
.marker:hover { fill:rgba(211,47,47,0.35); }

#tooltip {
  position:absolute; pointer-events:none; display:none;
  background:rgba(255,255,255,0.97); border:none; border-radius:14px;
  padding:14px 18px; font-size:14px; line-height:1.6; max-width:600px;
  z-index:100; box-shadow:0 12px 40px rgba(0,0,0,.18), 0 0 0 1px rgba(0,0,0,.04);
}
#tooltip .tt-title  { font-weight:700; font-size:17px; color:var(--ink); margin-bottom:4px; }
#tooltip .tt-meta   { color:var(--ink2); margin-bottom:6px; }
#tooltip table      { border-collapse:collapse; width:100%; font-size:13.5px; }
#tooltip th         { color:var(--ink3); font-weight:600; text-align:right; padding:1px 6px; border-bottom:1px solid #eee; }
#tooltip td         { text-align:right; padding:2px 8px; font-variant-numeric:tabular-nums; }
#tooltip th:first-child, #tooltip td:first-child { text-align:left; }
#tooltip tr.cur td  { background:#eef5ff; }
#tooltip tr.dim td  { color:#aaa; }

#colorbar-container { position:absolute; right:20px; top:20px; background:rgba(255,255,255,.88);
                      padding:10px 12px; border-radius:14px; box-shadow:0 4px 24px rgba(0,0,0,.08);
                      -webkit-backdrop-filter:blur(10px); backdrop-filter:blur(10px); }
#colorbar-canvas    { width:24px; height:220px; border:none; border-radius:5px; display:block; }
#cb-title  { font-size:13px; font-weight:600; color:var(--ink); text-align:right; margin-bottom:6px; max-width:260px; }
#cb-labels { position:relative; width:72px; height:220px; flex-shrink:0; }

.filter-row { display:inline-flex; align-items:center; gap:6px; background:var(--fill);
              border:1px solid var(--line); border-radius:12px; padding:6px 10px; font-size:14px; }
.filter-row select, .filter-row input {
  background:#fff; color:var(--ink); border:1px solid var(--line); border-radius:8px; padding:4px 8px; font-size:14px; font-family:inherit; }
.filter-row input[type=number] { width:80px; }
.filter-row button { border:none; border-radius:999px; padding:4px 12px; cursor:pointer; font-size:14px; font-family:inherit; }
.filter-row .f-apply  { background:var(--blue); color:#fff; }
.filter-row .f-remove { background:#e8e8ed; color:var(--ink); }
.filter-row.active    { border-color:var(--blue); background:#eef5ff; }

/* Inside the website (an iframe): no duplicate title, natural 2:1 map height;
   the page sizes the frame from the height posted at the end of this file */
html.embedded #header h1 { display:none; }
html.embedded, html.embedded body { height:auto; overflow:visible; }
html.embedded #map-container { flex:none; aspect-ratio:2 / 1; }

/* Phones */
@media (max-width: 600px) {
  #header { padding:12px 14px; gap:10px; }
  #header h1 { white-space:normal; font-size:17px; }
  .ctrl { flex-wrap:wrap; }
  .ctrl:has(select) { flex:1 1 100%; min-width:0; }
  .ctrl select { flex:1 1 auto; min-width:0; max-width:none; }
  #time-ctrl input[type=datetime-local] { flex:1 1 40%; min-width:0; }
  .ctrl button { padding:6px 12px; }
  #survey-btns { flex-wrap:wrap; }
  #info-bar { padding:8px 14px; gap:4px 14px; font-size:13px; flex-wrap:wrap; white-space:normal; }
  #hint { display:none; }
  #timeline-wrap { padding:4px 14px 0; }
  #tl-caption { width:120px; font-size:11px; }
  #colorbar-container { transform:scale(.55); transform-origin:top right; right:8px; top:8px; }
  #tooltip { max-width:calc(100vw - 24px); }
  html.embedded #map-container { aspect-ratio:auto; height:62vw; min-height:220px; }
}
/* == phone layout == */
#ctrl-toggle { display:none; }
@media (max-width: 600px) {
  /* Controls: only "Color by" until "More options" is tapped */
  #ctrl-toggle { display:inline-block; margin-left:auto; }
  #header.collapsed > .ctrl ~ .ctrl { display:none; }
  #header > .ctrl:first-of-type { flex-wrap:wrap; }
  /* Scrolling page with the map at its natural 2:1 shape (standalone and embedded) */
  html, body, html.embedded, html.embedded body { height:auto; overflow:visible; }
  #map-container, html.embedded #map-container { flex:none; height:auto; min-height:0; aspect-ratio:auto; }
  #map-container svg { height:auto; aspect-ratio:2 / 1; }
  /* Timeline caption above the chart so the chart gets the full width */
  #timeline-wrap { flex-direction:column; align-items:stretch; gap:2px; padding-top:6px; }
  #tl-caption { width:auto; }
  #timeline { flex:none; width:100%; height:62px; }
}
/* Horizontal colour bar under the map (phones) */
#colorbar-container.horiz { position:static; transform:none; margin:4px 14px 12px; padding:0;
  background:none; box-shadow:none; -webkit-backdrop-filter:none; backdrop-filter:none; border-radius:0; }
#colorbar-container.horiz > div { flex-direction:column-reverse !important; align-items:stretch !important; gap:3px !important; }
#colorbar-container.horiz #cb-title { text-align:left; font-size:12px; margin-bottom:4px; max-width:none; }
#colorbar-container.horiz #colorbar-canvas { width:100%; height:10px; }
#colorbar-container.horiz #cb-labels { width:auto; height:15px; }
</style>
</head>
<body>

<div id="header">
  <h1>__TITLE__</h1>
  <div class="ctrl">
    <label for="color-qty">Color by:</label>
    <select id="color-qty">
      <option value="n" selected>N exposures</option>
      <option value="t">Total exposure time (s)</option>
      <option value="np">N programs</option>
      <option value="nf">N filters</option>
    </select>
    <label><input type="checkbox" id="log-scale"> log</label>
  </div>
  <div class="ctrl"><label for="sel-prog">Program:</label><select id="sel-prog"></select></div>
  <div class="ctrl"><label for="sel-etype">Exp. type:</label><select id="sel-etype"></select></div>
  <div class="ctrl"><label for="sel-filt">Filter:</label><select id="sel-filt"></select></div>
  <div class="ctrl"><label for="sel-dith">Dither:</label><select id="sel-dith"></select></div>
  <div class="ctrl" id="time-ctrl"><label>UTC from</label><input type="datetime-local" id="t-from" step="3600">
    <label>to</label><input type="datetime-local" id="t-to" step="3600"><button id="t-all-btn">All dates</button></div>
  <div class="ctrl">
    <button id="zoom-sel-btn">Zoom to selection</button>
    <button id="reset-view-btn">Full sky</button>
  </div>
  <div class="ctrl">
    <button id="toggle-gal-btn" class="overlay-on">Galactic Plane</button>
    <button id="toggle-ecl-btn" class="overlay-on">Ecliptic</button>
    <button id="toggle-mk-btn"  class="overlay-on">Field markers</button>
    <span id="survey-btns" style="display:flex; gap:6px;"></span>
  </div>
  <div class="ctrl">
    <button id="add-filter-btn">+ Add Filter</button>
    <button id="toggle-filters-btn">Filters: ON</button>
    <button id="clear-all-btn">Clear All</button>
  </div>
</div>

<div id="filters-bar"></div>

<div id="info-bar">
  <span>Cells: <b id="n-cells"></b></span>
  <span>Area: <b id="area"></b> deg&sup2;</span>
  <span>Exposures: <b id="n-exp"></b></span>
  <span>Zoom: <b id="zoom-level">1.0x</b></span>
  <span>Cursor (RA, Dec): <b id="cursor-pos">-</b></span>
  <span id="hint">scroll = zoom, drag = pan, double-click = zoom in, click a red marker = zoom to field</span>
  <span id="sel-info"></span>
</div>

<div id="timeline-wrap">
  <div id="tl-caption"></div>
  <canvas id="timeline"></canvas>
</div>

<div id="map-container">
  <svg id="map" role="img" aria-label="Sky coverage of Roman Wide Field Instrument commissioning exposures"></svg>
  <div id="tooltip"></div>
  <div id="colorbar-container">
    <div id="cb-title"></div>
    <div style="display:flex; align-items:flex-start; gap:4px;">
      <div id="cb-labels"></div>
      <canvas id="colorbar-canvas"></canvas>
    </div>
  </div>
</div>


<script>
// ============================================================
// Data (written by footprint_viewer.ipynb)
// ============================================================
const META        = __META_JSON__;
// COMBOS[i] = [program, exposure_type, optical_element, n_unique_exposures, dither, time_bin]
const COMBOS      = __COMBOS_JSON__;
// TBINS[k] = UTC start of time bin k (META.time_bin_hours long); time_bin = -1 if unknown
const TBINS       = __TBINS_JSON__;
const PROG_TITLES = __PROG_JSON__;
// CELLS[i] = [ra0, ra1, dec0, dec1, area_arcmin2, [[combo_idx, n_exp, t_exp_s], ...]]
const CELLS       = __CELLS_JSON__;
// MARKERS[i] = [ra, dec, ra_min, ra_max, dec_min, dec_max, [[combo_idx, n_exp], ...]]
const MARKERS     = __MARKERS_JSON__;
const GALACTIC_LINES = __GAL_JSON__;
const ECLIPTIC_LINE  = __ECL_JSON__;
// SURVEYS[k] = {name, color, dash, title, area_deg2, lines: [[[ra, dec], ...], ...]};
// bit (1 << k) of CELLS[i][6] is set when the cell center is inside SURVEYS[k]
const SURVEYS        = __SURVEYS_JSON__;

const QTY_META = {
  n:  { label: "N exposures",             fmt: 0, pct: [0.01, 0.99] },
  t:  { label: "Total exposure time (s)", fmt: 0, pct: [0.01, 0.99] },
  np: { label: "N programs",              fmt: 0, pct: [0, 1] },
  nf: { label: "N filters",               fmt: 0, pct: [0, 1] },
};

// ============================================================
// Mollweide projection (RA increases to the left, RA=0 at center)
// ============================================================
const PI = Math.PI, HALF_PI = PI/2, DEG = PI/180, SQRT2 = Math.sqrt(2);

function mollweideRaw(lambda, phi) {
  let theta = phi;
  if (Math.abs(phi) < HALF_PI) {
    const k = PI * Math.sin(phi);
    for (let i = 0; i < 25; i++) {
      const t2 = 2*theta, d = (t2 + Math.sin(t2) - k)/(2 + 2*Math.cos(t2));
      theta -= d;
      if (Math.abs(d) < 1e-10) break;
    }
  }
  return [(2*SQRT2/PI)*lambda*Math.cos(theta), SQRT2*Math.sin(theta)];
}
function projectPoint(ra, dec) {
  const lon = ra > 180 ? ra - 360 : ra;
  return mollweideRaw(-lon*DEG, dec*DEG);
}

const WIDTH = 1400, HEIGHT = 700;
const SCALE = Math.min(WIDTH/(4*SQRT2), HEIGHT/(2*SQRT2)) * 0.95;
const CX = WIDTH/2, CY = HEIGHT/2;
const PX_PER_DEG = (2*SQRT2/PI) * SCALE * DEG;      // map px per degree near the center

function toSVG(ra, dec) {
  const [x, y] = projectPoint(ra, dec);
  return [CX + x*SCALE, CY - y*SCALE];
}
function fromSVG(px, py) {                         // inverse Mollweide; null if off the map
  const x = (px - CX)/SCALE, y = (CY - py)/SCALE;
  if (Math.abs(y) > SQRT2) return null;
  const theta = Math.asin(y/SQRT2);
  const phi = Math.asin((2*theta + Math.sin(2*theta))/PI);
  const c = Math.cos(theta);
  const lambda = c < 1e-12 ? 0 : PI*x/(2*SQRT2*c);
  if (Math.abs(lambda) > PI) return null;
  let ra = -lambda/DEG;
  if (ra < 0) ra += 360;
  return [ra, phi/DEG];
}

// ============================================================
// Helpers
// ============================================================
const NS = "http://www.w3.org/2000/svg";
const DEGSYM = String.fromCharCode(176), SQ2 = String.fromCharCode(178);
const svg = document.getElementById("map");

function mk(tag, attrs, parent) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) e.setAttribute(k, v);
  if (parent) parent.appendChild(e);
  return e;
}
function ptsToPathD(pts) {   // pts already in map (SVG) coordinates
  return "M" + pts.map(p => p[0].toFixed(3) + "," + p[1].toFixed(3)).join("L");
}
function esc(s) {
  return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}
function fmtVal(v, fmt) {
  return (v == null || !isFinite(v)) ? "-" : Number(v).toFixed(fmt);
}
function fmtInt(v) { return Number(v).toLocaleString("en-US"); }

// Split a [[ra, dec], ...] polyline where it crosses the RA = 180 seam.
function splitAtMapEdge(radec) {
  const segs = []; let cur = []; let prevX = null;
  for (const [ra, dec] of radec) {
    const p = toSVG(ra, dec);
    if (prevX !== null && Math.abs(p[0] - prevX) > 200) {
      if (cur.length > 1) segs.push(cur);
      cur = [];
    }
    cur.push(p); prevX = p[0];
  }
  if (cur.length > 1) segs.push(cur);
  return segs;
}

function colormap(t) {
  t = Math.max(0, Math.min(1, t));
  const stops = [
    [0.0,  0.18,0.0, 0.53],[0.15,0.0, 0.24,0.95],[0.30,0.0, 0.75,0.95],
    [0.45,0.0, 0.85,0.25],[0.60,0.55,0.90,0.0 ],[0.75,1.0, 0.85,0.0 ],
    [0.90,1.0, 0.45,0.0 ],[1.0, 0.8, 0.0, 0.0 ],
  ];
  for (let i = 0; i < stops.length-1; i++) {
    if (t <= stops[i+1][0]) {
      const f = (t-stops[i][0])/(stops[i+1][0]-stops[i][0]);
      const r = Math.round(255*(stops[i][1]+f*(stops[i+1][1]-stops[i][1])));
      const g = Math.round(255*(stops[i][2]+f*(stops[i+1][2]-stops[i][2])));
      const b = Math.round(255*(stops[i][3]+f*(stops[i+1][3]-stops[i][3])));
      return `rgb(${r},${g},${b})`;
    }
  }
  return "rgb(204,0,0)";
}

// ============================================================
// Static layers
// ============================================================
svg.setAttribute("viewBox", `0 0 ${WIDTH} ${HEIGHT}`);
const viewport = mk("g", { id: "viewport" }, svg);

function makeGraticule(group, step, cls) {
  for (let ra = 0; ra < 360; ra += step) {
    const pts = [];
    for (let dec = -90; dec <= 90; dec += Math.min(step, 1)) pts.push(toSVG(ra, dec));
    mk("path", { class: "graticule " + cls, d: ptsToPathD(pts) }, group);
  }
  for (let dec = -90 + step; dec < 90; dec += step) {
    const pts = [];
    for (let ra = 0; ra <= 360; ra += Math.min(step, 1)) pts.push(toSVG(ra, dec));
    mk("path", { class: "graticule " + cls, d: ptsToPathD(pts) }, group);
  }
}

const outline = [];
for (let lat = -90; lat <= 90; lat += 0.5) outline.push(toSVG(180.001, lat));
for (let lat = 90; lat >= -90; lat -= 0.5) outline.push(toSVG(179.999, lat));
mk("path", { class: "outline", d: ptsToPathD(outline) + "Z", fill: "#fcfcfc" }, viewport);

const gratFine = mk("g", {}, viewport);  makeGraticule(gratFine, 1,  "grat-fine");
const gratMid  = mk("g", {}, viewport);  makeGraticule(gratMid,  5,  "grat-mid");
const gratMain = mk("g", {}, viewport);  makeGraticule(gratMain, 30, "");

const labelsG = mk("g", {}, viewport);
for (let ra = 0; ra < 360; ra += 30) {
  const [x, y] = toSVG(ra, -5);
  mk("text", { x, y: y + 6, "text-anchor": "middle", "font-size": 16, fill: "#777" }, labelsG).textContent = ra + DEGSYM;
}
for (let dec = -60; dec <= 60; dec += 30) {
  if (dec === 0) continue;
  const [x, y] = toSVG(0, dec);
  mk("text", { x: x + 8, y: y + 6, "font-size": 16, fill: "#777" }, labelsG).textContent = (dec > 0 ? "+" : "") + dec + DEGSYM;
}

// Footprint cells
const cellsG = mk("g", {}, viewport);
const cellEls = [], cellBox = [];
for (let i = 0; i < CELLS.length; i++) {
  const [ra0, ra1, d0, d1] = CELLS[i];
  if (ra0 < 180 && ra1 > 180) { cellEls.push(null); cellBox.push(null); continue; }  // straddles seam
  const pts = [toSVG(ra0, d0), toSVG(ra1, d0), toSVG(ra1, d1), toSVG(ra0, d1)];
  const e = mk("polygon", { class: "cell", points: pts.map(p => p[0].toFixed(4) + "," + p[1].toFixed(4)).join(" ") }, cellsG);
  e.dataset.idx = i;
  cellEls.push(e);
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  cellBox.push([Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)]);
}

// Overlays
const galG = mk("g", {}, viewport);
const galStyle = { "0": ["", 1.8, 0.9], "15": ["6,4", 1.1, 0.75], "-15": ["6,4", 1.1, 0.75] };
for (const [key, line] of Object.entries(GALACTIC_LINES)) {
  const [dash, w, op] = galStyle[key];
  for (const seg of splitAtMapEdge(line)) {
    const e = mk("path", { class: "overlay", d: ptsToPathD(seg), stroke: "#666", "stroke-width": w, "stroke-opacity": op }, galG);
    if (dash) e.setAttribute("stroke-dasharray", dash);
  }
}
const eclG = mk("g", {}, viewport);
for (const seg of splitAtMapEdge(ECLIPTIC_LINE)) {
  mk("path", { class: "overlay", d: ptsToPathD(seg), stroke: "#e69500", "stroke-width": 1.5, "stroke-opacity": 0.9, "stroke-dasharray": "2,3" }, eclG);
}

// Other-survey footprint outlines
const surveyG = SURVEYS.map(s => {
  const g = mk("g", {}, viewport);
  for (const line of s.lines) for (const seg of splitAtMapEdge(line)) {
    const e = mk("path", { class: "overlay", d: ptsToPathD(seg), stroke: s.color, "stroke-width": 1.8, "stroke-opacity": 0.9 }, g);
    if (s.dash) e.setAttribute("stroke-dasharray", s.dash);
  }
  return g;
});
const inSurvey = (c, k) => (((c[6] || 0) >> k) & 1) === 1;

// Field markers (visible when zoomed out, so small fields can be found)
const markersG = mk("g", {}, viewport);
const markerEls = [];
for (let i = 0; i < MARKERS.length; i++) {
  const [x, y] = toSVG(MARKERS[i][0], MARKERS[i][1]);
  const e = mk("circle", { class: "marker", cx: x, cy: y, r: 6 }, markersG);
  e.dataset.midx = i;
  markerEls.push(e);
}
const MARKER_MAXK = Math.max(3, 2.5 / (META.cell_arcmin/60 * PX_PER_DEG));  // hide once cells are ~2.5 px

// ============================================================
// View (zoom / pan)
// ============================================================
const view = { k: 1, x: 0, y: 0 };
const MAXK = 5000;
let galVisible = true, eclVisible = true, mkVisible = true;
let viewPending = false;

function applyView() {
  viewPending = false;
  viewport.setAttribute("transform", `translate(${view.x},${view.y}) scale(${view.k})`);
  gratMid.style.display  = view.k >= 6  ? "" : "none";
  gratFine.style.display = view.k >= 40 ? "" : "none";
  labelsG.style.display  = view.k < 2   ? "" : "none";
  markersG.style.display = (mkVisible && view.k < MARKER_MAXK) ? "" : "none";
  const r = 6 / view.k;
  for (const m of markerEls) m.setAttribute("r", r);
  document.getElementById("zoom-level").textContent = view.k.toFixed(1) + "x";
}
function scheduleView() { if (!viewPending) { viewPending = true; requestAnimationFrame(applyView); } }

function svgPoint(evt) {        // screen -> viewBox coordinates (handles letterboxing)
  const m = svg.getScreenCTM().inverse();
  return [m.a * evt.clientX + m.c * evt.clientY + m.e, m.b * evt.clientX + m.d * evt.clientY + m.f];
}
function toMap(p) { return [(p[0] - view.x)/view.k, (p[1] - view.y)/view.k]; }

function zoomAt(p, factor) {
  const k2 = Math.max(1, Math.min(MAXK, view.k * factor));
  view.x = p[0] - (p[0] - view.x) * k2 / view.k;
  view.y = p[1] - (p[1] - view.y) * k2 / view.k;
  view.k = k2;
  scheduleView();
}
function fitBox(x0, x1, y0, y1) {
  const bw = Math.max(x1 - x0, 1e-3) * 1.25, bh = Math.max(y1 - y0, 1e-3) * 1.25;
  const k = Math.max(1, Math.min(MAXK, Math.min(WIDTH/bw, HEIGHT/bh)));
  view.k = k;
  view.x = WIDTH/2  - k*(x0 + x1)/2;
  view.y = HEIGHT/2 - k*(y0 + y1)/2;
  applyView();
}
function resetView() { view.k = 1; view.x = 0; view.y = 0; applyView(); }

svg.addEventListener("wheel", e => {
  e.preventDefault();
  zoomAt(svgPoint(e), Math.exp(-e.deltaY * 0.0015));
}, { passive: false });
svg.addEventListener("dblclick", e => { e.preventDefault(); zoomAt(svgPoint(e), 3); });

let drag = null, justDragged = false;
svg.addEventListener("mousedown", e => {
  if (e.button !== 0) return;
  drag = { sx: e.clientX, sy: e.clientY, x: view.x, y: view.y, moved: false };
});
window.addEventListener("mousemove", e => {
  if (!drag) return;
  const f = 1 / svg.getScreenCTM().a;
  const dx = (e.clientX - drag.sx) * f, dy = (e.clientY - drag.sy) * f;
  if (Math.abs(dx) + Math.abs(dy) > 3) { drag.moved = true; svg.classList.add("dragging"); hideTooltip(); }
  if (drag.moved) { view.x = drag.x + dx; view.y = drag.y + dy; scheduleView(); }
});
window.addEventListener("mouseup", () => {
  justDragged = !!(drag && drag.moved);
  drag = null; svg.classList.remove("dragging");
});

svg.addEventListener("mousemove", e => {
  const c = fromSVG(...toMap(svgPoint(e)));
  document.getElementById("cursor-pos").textContent = c ? `${c[0].toFixed(4)}, ${c[1] >= 0 ? "+" : ""}${c[1].toFixed(4)}` : "-";
});

// ============================================================
// Selection, values, colors
// ============================================================
const selProg = document.getElementById("sel-prog");
const selEtype = document.getElementById("sel-etype");
const selFilt = document.getElementById("sel-filt");
const selDith = document.getElementById("sel-dith");
const qtySel = document.getElementById("color-qty");
const logBox = document.getElementById("log-scale");

function fillSelect(sel, items, allLabel) {
  sel.innerHTML = `<option value="ALL">${esc(allLabel)}</option>` +
    items.map(([v, label]) => `<option value="${esc(v)}">${esc(label)}</option>`).join("");
}
function nexpBy(idx) {          // unique exposures per value of COMBOS column idx
  const m = new Map();
  for (const c of COMBOS) m.set(String(c[idx]), (m.get(String(c[idx])) || 0) + c[3]);
  return [...m.entries()].sort((a, b) => a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0);
}
const totalExp = COMBOS.reduce((s, c) => s + c[3], 0);
fillSelect(selProg, nexpBy(0).map(([p, n]) => {
  const t = PROG_TITLES[p]; return [p, `${p}${t ? " - " + t : ""} (${fmtInt(n)})`];
}), `All programs (${fmtInt(totalExp)})`);
fillSelect(selEtype, nexpBy(1).map(([v, n]) => [v, `${v} (${fmtInt(n)})`]), "All types");
fillSelect(selFilt,  nexpBy(2).map(([v, n]) => [v, `${v} (${fmtInt(n)})`]), "All filters");
fillSelect(selDith,  nexpBy(4).map(([v, n]) => [v, `${v} (${fmtInt(n)})`]), "All dither patterns");

const comboMatch = new Uint8Array(COMBOS.length);

// ---- Observing-time selection (inclusive bin range tLo..tHi)
const NT = TBINS.length, TB_MS = META.time_bin_hours * 3600e3;
const tFrom = document.getElementById("t-from"), tTo = document.getElementById("t-to");
const tl = document.getElementById("timeline");
const tcount = new Float64Array(NT);
let tLo = 0, tHi = NT - 1, tlDrag = null;
let vLo = 0, vHi = NT - 1;          // bins shown on the timeline: zooms to the selected range
const tbinStart = k => Date.parse(TBINS[0] + ":00Z") + k * TB_MS;
const isoMin = ms => new Date(ms).toISOString().slice(0, 16);
const binLabel = k => k < 0 ? "-" : (META.time_bin_hours < 24 ? TBINS[k].replace("T", " ") : TBINS[k].slice(0, 10));

function setTimeRange(lo, hi, fromInputs) {
  tLo = Math.max(0, Math.min(lo, hi)); tHi = Math.min(NT - 1, Math.max(lo, hi));
  vLo = tLo; vHi = tHi;
  if (!fromInputs && NT) { tFrom.value = isoMin(tbinStart(tLo)); tTo.value = isoMin(tbinStart(tHi) + TB_MS); }
  updateSelection();
}
function rangeFromInputs() {
  const a = Date.parse(tFrom.value + ":00Z"), b = Date.parse(tTo.value + ":00Z");
  if (!isFinite(a) || !isFinite(b) || !NT) return;
  setTimeRange(Math.floor((a - tbinStart(0)) / TB_MS), Math.ceil((b - tbinStart(0)) / TB_MS) - 1, true);
}
const TL = { L: 44, R: 8, T: 18, B: 16 };      // T leaves room for event labels
// Commissioning events marked on the timeline (edit here).
// Give either utc (exact time) or day (days since EVENT_EPOCH, the start of the initial cooldown);
// days > 0 would shade a period after the event.
const EVENT_EPOCH = "2026-09-12T01:25:50.714Z";
const EVENTS = [
  { utc: "2026-09-12T01:25:50.714Z", label: "Initial cooldown" },
  { utc: "2026-09-23T08:00:00Z",     label: "Decon #2" },   // ~4 AM EDT
  { utc: "2026-10-19T15:08:00Z",     label: "Decon #3" },
  { utc: "2026-11-18T21:26:00Z",     label: "Dryout" },
];
const evStart = ev => ev.utc ? Date.parse(ev.utc) : Date.parse(EVENT_EPOCH) + ev.day * 864e5;
const evDay   = ev => ((evStart(ev) - Date.parse(EVENT_EPOCH)) / 864e5).toFixed(2);
const evDate  = ev => new Date(evStart(ev)).toISOString().slice(0, 16).replace("T", " ");
function drawEvents(g, W, bw, ph) {
  const t0 = tbinStart(vLo), xMax = W - TL.R, pxPerMs = bw / TB_MS;
  g.save();
  g.font = '600 11px -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif';
  g.textAlign = "left"; g.textBaseline = "top";
  let pinned = null;                                 // latest event before the visible range
  const labels = [];
  for (const ev of EVENTS) {
    const x = TL.L + (evStart(ev) - t0) * pxPerMs;
    if (x > xMax) continue;
    if (ev.days) {                                   // shaded period (e.g. dryout)
      const x0 = Math.max(TL.L, x), x1 = Math.min(xMax, x + ev.days * 864e5 * pxPerMs);
      if (x1 > x0) { g.fillStyle = "rgba(255,149,0,0.16)"; g.fillRect(x0, TL.T, x1 - x0, ph); }
    }
    if (x < TL.L) { pinned = ev; continue; }
    g.strokeStyle = "#ff9500"; g.lineWidth = 1.5;
    g.beginPath(); g.moveTo(Math.round(x) + 0.5, TL.T - 3); g.lineTo(Math.round(x) + 0.5, TL.T + ph); g.stroke();
    labels.push([ev.label + (ev.note ? " \u00B7 " + ev.note : ""), x + 3]);
  }
  g.fillStyle = "#b25000";
  let end = -Infinity;
  for (const [text, lx] of labels) {                 // events in range get their labels first
    if (lx < end + 6) continue;                      // skip labels that would overlap (narrow screens)
    g.fillText(text, lx, 2); end = lx + g.measureText(text).width;
  }
  if (pinned) {                                      // then the pinned one, only if it fits
    const text = "\u25C2 " + pinned.label + " " + evDate(pinned).slice(5, 10);
    const room = labels.length ? labels[0][1] - 6 : xMax;
    if (TL.L + g.measureText(text).width <= room) g.fillText(text, TL.L, 2);
  }
  g.restore();
}
function drawTimeline() {
  if (!NT) return;
  const W = tl.clientWidth, H = tl.clientHeight, dpr = window.devicePixelRatio || 1;
  if (!W || !H) return;
  tl.width = Math.round(W * dpr); tl.height = Math.round(H * dpr);
  const g = tl.getContext("2d");
  g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
  const lo = tlDrag ? Math.min(tlDrag.a, tlDrag.b) : tLo, hi = tlDrag ? Math.max(tlDrag.a, tlDrag.b) : tHi;
  const nv = vHi - vLo + 1;
  let mx = 1; for (let k = vLo; k <= vHi; k++) mx = Math.max(mx, tcount[k]);
  const bw = (W - TL.L - TL.R) / nv, ph = H - TL.T - TL.B;
  g.fillStyle = "rgba(0,113,227,0.10)";
  g.fillRect(TL.L + (lo - vLo) * bw, TL.T, (hi - lo + 1) * bw, ph);
  for (let k = vLo; k <= vHi; k++) {
    if (!tcount[k]) continue;
    const h = Math.max(1, ph * tcount[k] / mx), gap = bw > 4 ? 1 : 0;
    g.fillStyle = (k >= lo && k <= hi) ? "#0071e3" : "#d2d2d7";
    g.fillRect(TL.L + (k - vLo) * bw + gap / 2, TL.T + ph - h, Math.max(1, bw - gap), h);
  }
  g.fillStyle = "#6e6e73"; g.font = '12px -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif';
  g.textAlign = "right"; g.textBaseline = "top"; g.fillText(fmtInt(mx), TL.L - 6, TL.T);
  g.textBaseline = "bottom"; g.fillText("0", TL.L - 6, TL.T + ph);
  g.fillRect(TL.L, TL.T + ph, W - TL.L - TL.R, 1);
  g.textAlign = "center"; g.textBaseline = "top";
  const step = Math.max(1, Math.ceil(80 / bw));
  for (let k = vLo; k <= vHi; k += step) {
    const x = TL.L + (k - vLo + 0.5) * bw;
    g.fillRect(x, TL.T + ph, 1, 3);
    g.fillText(META.time_bin_hours < 24 ? TBINS[k].slice(5).replace("T", " ") : TBINS[k].slice(5, 10), x, TL.T + ph + 3);
  }
  drawEvents(g, W, bw, ph);
}
function tlBin(e) {
  const r = tl.getBoundingClientRect();
  const nv = vHi - vLo + 1;
  return Math.max(vLo, Math.min(vHi, vLo + Math.floor((e.clientX - r.left - TL.L) / ((r.width - TL.L - TL.R) / nv))));
}
if (NT) {
  tl.addEventListener("mousedown", e => { e.preventDefault(); tlDrag = { a: tlBin(e), b: tlBin(e) }; drawTimeline(); });
  window.addEventListener("mousemove", e => { if (tlDrag) { tlDrag.b = tlBin(e); drawTimeline(); } });
  window.addEventListener("mouseup", () => {
    if (!tlDrag) return;
    const d = tlDrag; tlDrag = null; setTimeRange(Math.min(d.a, d.b), Math.max(d.a, d.b));
  });
  tl.addEventListener("dblclick", () => setTimeRange(0, NT - 1));
  tl.addEventListener("mousemove", e => {
    const k = tlBin(e), s = tbinStart(k), en = s + TB_MS;
    const evs = EVENTS.filter(ev => { const a = evStart(ev), b = a + (ev.days || 0) * 864e5; return a < en && Math.max(b, a + 1) > s; })
                      .map(ev => `${ev.label}: day ${evDay(ev)} (${evDate(ev)} UTC)${ev.note ? ", " + ev.note : ""}`);
    tl.title = `${binLabel(k)} UTC: ${fmtInt(tcount[k])} exposures` + (evs.length ? "\n" + evs.join("\n") : "");
  });
  window.addEventListener("resize", drawTimeline);
  tFrom.addEventListener("change", rangeFromInputs);
  tTo.addEventListener("change", rangeFromInputs);
  document.getElementById("t-all-btn").addEventListener("click", () => setTimeRange(0, NT - 1));
  document.getElementById("tl-caption").textContent =
    `Exposures per ${META.time_bin_hours === 24 ? "day" : META.time_bin_hours + " h"} (UTC). Drag to zoom in; double-click = all dates`;
} else {
  document.getElementById("time-ctrl").style.display = "none";
  document.getElementById("timeline-wrap").style.display = "none";
}
let VALS = [];

function cellValues(c) {
  let n = 0, t = 0; const ps = new Set(), fs = new Set();
  for (const [ci, cn, ct] of c[5]) {
    if (!comboMatch[ci]) continue;
    n += cn; t += ct; ps.add(COMBOS[ci][0]); fs.add(COMBOS[ci][2]);
  }
  return { n, t, np: ps.size, nf: fs.size };
}

function updateSelection() {
  const p = selProg.value, et = selEtype.value, f = selFilt.value, dz = selDith.value;
  const allTime = tLo <= 0 && tHi >= NT - 1;          // full range also keeps exposures without a time
  tcount.fill(0);
  for (let i = 0; i < COMBOS.length; i++) {
    const c = COMBOS[i];
    const other = (p === "ALL" || String(c[0]) === p) && (et === "ALL" || c[1] === et) &&
                  (f === "ALL" || c[2] === f) && (dz === "ALL" || c[4] === dz);
    if (other && c[5] >= 0) tcount[c[5]] += c[3];
    comboMatch[i] = (other && (allTime || (c[5] >= tLo && c[5] <= tHi))) ? 1 : 0;
  }
  drawTimeline();
  VALS = CELLS.map(cellValues);
  updateColors();
  updateMarkers();
  updateInfo();
  updateHighlights();
}

function updateColors() {
  const qty = qtySel.value, meta = QTY_META[qty], useLog = logBox.checked;
  const tr = v => useLog ? Math.log10(v) : v;
  const finite = [];
  for (let i = 0; i < CELLS.length; i++) if (cellEls[i] && VALS[i][qty] > 0) finite.push(tr(VALS[i][qty]));
  finite.sort((a, b) => a - b);
  let vmin = 0, vmax = 1;
  if (finite.length) {
    vmin = finite[Math.floor((finite.length - 1) * meta.pct[0])];
    vmax = finite[Math.floor((finite.length - 1) * meta.pct[1])];
  }
  const range = (vmax - vmin) || 1;
  for (let i = 0; i < CELLS.length; i++) {
    const e = cellEls[i]; if (!e) continue;
    const v = VALS[i][qty];
    if (!(v > 0)) { e.style.display = "none"; continue; }
    e.style.display = "";
    e.setAttribute("fill", colormap((tr(v) - vmin)/range));
    e.setAttribute("fill-opacity", "0.85");
  }
  drawColorbar(vmin, vmax, meta.label + (useLog ? " [log10]" : ""), useLog ? 2 : meta.fmt, useLog);
}

function drawColorbar(vmin, vmax, label, fmt, useLog) {
  window._cbLast = [vmin, vmax, label, fmt, useLog];
  const cbBox = document.getElementById("colorbar-container");
  const horiz = !!(window.matchMedia && window.matchMedia("(max-width: 600px)").matches);
  cbBox.classList.toggle("horiz", horiz);
  if (horiz) {
    const c = document.getElementById("colorbar-canvas"), cx = c.getContext("2d");
    c.width = 220; c.height = 1;
    for (let x = 0; x < 220; x++) { cx.fillStyle = colormap(x/219); cx.fillRect(x, 0, 1, 1); }
    document.getElementById("cb-title").textContent = label;
    const lab = document.getElementById("cb-labels");
    lab.innerHTML = "";
    for (let i = 0; i <= 4; i++) {
      const frac = i/4, v = vmin + frac*(vmax - vmin);
      const el = document.createElement("div");
      const tx = i === 0 ? "0" : i === 4 ? "-100%" : "-50%";
      el.style.cssText = `position:absolute; top:0; left:${frac*100}%; transform:translateX(${tx}); font-size:11px; color:#1d1d1f; font-variant-numeric:tabular-nums; white-space:nowrap;`;
      el.textContent = useLog ? Number(Math.pow(10, v)).toPrecision(3) : v.toFixed(fmt);
      lab.appendChild(el);
    }
    return;
  }
  const canvas = document.getElementById("colorbar-canvas");
  const ctx = canvas.getContext("2d");
  canvas.width = 24; canvas.height = 220;
  for (let y = 0; y < 220; y++) { ctx.fillStyle = colormap(1 - y/219); ctx.fillRect(0, y, 24, 1); }
  document.getElementById("cb-title").textContent = label;
  const labelsDiv = document.getElementById("cb-labels");
  labelsDiv.innerHTML = "";
  for (let i = 0; i <= 5; i++) {
    const frac = i/5, v = vmax - frac*(vmax - vmin);
    const el = document.createElement("div");
    el.style.cssText = `position:absolute; right:0; top:${Math.round(frac*220) - 8}px; font-size:13px; color:#1d1d1f; font-variant-numeric:tabular-nums; text-align:right; white-space:nowrap;`;
    el.textContent = useLog ? Number(Math.pow(10, v)).toPrecision(3) : v.toFixed(fmt);
    labelsDiv.appendChild(el);
  }
}

function updateMarkers() {
  for (let i = 0; i < MARKERS.length; i++) {
    const any = MARKERS[i][6].some(([ci]) => comboMatch[ci]);
    markerEls[i].style.display = any ? "" : "none";
  }
}

function updateInfo() {
  let n = 0, area = 0;
  for (let i = 0; i < CELLS.length; i++) if (cellEls[i] && VALS[i].n > 0) { n++; area += CELLS[i][4]; }
  let nexp = 0;
  for (let i = 0; i < COMBOS.length; i++) if (comboMatch[i]) nexp += COMBOS[i][3];
  document.getElementById("n-cells").textContent = fmtInt(n);
  document.getElementById("area").textContent = (area/3600).toFixed(2);
  document.getElementById("n-exp").textContent = fmtInt(nexp);
}

function zoomToSelection() {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  for (let i = 0; i < CELLS.length; i++) {
    if (!cellEls[i] || !(VALS[i].n > 0)) continue;
    const b = cellBox[i];
    x0 = Math.min(x0, b[0]); x1 = Math.max(x1, b[1]); y0 = Math.min(y0, b[2]); y1 = Math.max(y1, b[3]);
  }
  if (isFinite(x0)) fitBox(x0, x1, y0, y1);
}

// ============================================================
// Tooltip
// ============================================================
const tooltip = document.getElementById("tooltip");
function hideTooltip() { tooltip.style.display = "none"; }
function placeTooltip(evt) {
  const rect = document.getElementById("map-container").getBoundingClientRect();
  tooltip.style.display = "block";
  let tx = evt.clientX - rect.left + 15, ty = evt.clientY - rect.top + 15;
  if (tx + tooltip.offsetWidth > rect.width) tx = evt.clientX - rect.left - tooltip.offsetWidth - 15;
  if (ty + tooltip.offsetHeight > rect.height) ty = Math.max(0, evt.clientY - rect.top - tooltip.offsetHeight - 15);
  tooltip.style.left = tx + "px"; tooltip.style.top = ty + "px";
}
function comboRows(entries, withTime) {
  const rows = entries.slice().sort((a, b) => (comboMatch[b[0]] - comboMatch[a[0]]) || (b[1] - a[1]));
  const MAXROWS = 18;
  let html = `<table><tr><th>Program</th><th>Type</th><th>Filter</th><th>Dither</th><th>Date (UTC)</th><th>N exp</th>${withTime ? "<th>t_exp (s)</th>" : ""}</tr>`;
  for (const r of rows.slice(0, MAXROWS)) {
    const c = COMBOS[r[0]];
    html += `<tr class="${comboMatch[r[0]] ? "cur" : "dim"}"><td>${esc(c[0])}</td><td>${esc(c[1])}</td><td>${esc(c[2])}</td><td>${esc(c[4])}</td><td>${binLabel(c[5])}</td><td>${fmtInt(r[1])}</td>${withTime ? `<td>${fmtVal(r[2], 0)}</td>` : ""}</tr>`;
  }
  html += "</table>";
  if (rows.length > MAXROWS) html += `<div class="tt-meta">... ${rows.length - MAXROWS} more rows</div>`;
  return html;
}
function showCellTooltip(i, evt) {
  const c = CELLS[i], v = VALS[i];
  const ra = (c[0] + c[1])/2, dec = (c[2] + c[3])/2;
  let html = `<div class="tt-title">RA ${ra.toFixed(4)}, Dec ${dec >= 0 ? "+" : ""}${dec.toFixed(4)}</div>`;
  html += `<div class="tt-meta">Cell ${fmtVal(c[4], 1)} arcmin&sup2; &nbsp;|&nbsp; selection: ${fmtInt(v.n)} exp, ${fmtVal(v.t, 0)} s, ${v.np} prog, ${v.nf} filt</div>`;
  if (SURVEYS.length) {
    const inS = SURVEYS.filter((s, k) => inSurvey(c, k)).map(s => esc(s.name));
    html += `<div class="tt-meta">In: ${inS.length ? inS.join(", ") : "none of " + SURVEYS.map(s => esc(s.name)).join(", ")}</div>`;
  }
  html += comboRows(c[5], true);
  tooltip.innerHTML = html;
  placeTooltip(evt);
}
function showMarkerTooltip(i, evt) {
  const m = MARKERS[i];
  const progs = [...new Set(m[6].map(([ci]) => String(COMBOS[ci][0])))];
  let html = `<div class="tt-title">${progs.map(p => esc(p) + (PROG_TITLES[p] ? " - " + esc(PROG_TITLES[p]) : "")).join("<br>")}</div>`;
  html += `<div class="tt-meta">Center (${m[0].toFixed(3)}, ${m[1].toFixed(3)}) &nbsp;|&nbsp; click to zoom</div>`;
  html += comboRows(m[6], false);
  tooltip.innerHTML = html;
  placeTooltip(evt);
}
cellsG.addEventListener("mousemove", e => { if (!drag && e.target.dataset.idx != null) showCellTooltip(+e.target.dataset.idx, e); });
cellsG.addEventListener("mouseleave", hideTooltip);
markersG.addEventListener("mousemove", e => { if (!drag && e.target.dataset.midx != null) showMarkerTooltip(+e.target.dataset.midx, e); });
markersG.addEventListener("mouseleave", hideTooltip);
markersG.addEventListener("click", e => {
  if (justDragged || e.target.dataset.midx == null) return;
  const m = MARKERS[+e.target.dataset.midx];
  const pts = [toSVG(m[2], m[4]), toSVG(m[3], m[4]), toSVG(m[3], m[5]), toSVG(m[2], m[5]), toSVG(m[0], m[1])];
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  hideTooltip();
  fitBox(Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys));
});

// ============================================================
// Threshold / coordinate filters (highlight matching cells)
// ============================================================
const filters = [];
let filterCounter = 0, filtersEnabled = true;
const filtersBar = document.getElementById("filters-bar");
const FILTER_QTYS = Object.entries(QTY_META).map(([k, m]) => [k, m.label]).concat([["ra", "RA center"], ["dec", "Dec center"]])
  .concat(SURVEYS.map((s, k) => ["in" + k, "In " + s.name]));
const isInQty = q => /^in\d+$/.test(q);

function addFilter() {
  const f = { id: filterCounter++, qty: "n", op: "gt", val: NaN, lo: NaN, hi: NaN, active: false };
  filters.push(f);
  const row = document.createElement("div");
  row.className = "filter-row";
  row.innerHTML = `
    <select class="f-qty">${FILTER_QTYS.map(([k, l]) => `<option value="${k}">${l}</option>`).join("")}</select>
    <span class="f-thresh"><select class="f-op"><option value="gt">&gt;</option><option value="lt">&lt;</option></select>
      <input type="number" class="f-val" step="any" placeholder="value"></span>
    <span class="f-range" style="display:none;">between <input type="number" class="f-lo" step="any" placeholder="min">
      and <input type="number" class="f-hi" step="any" placeholder="max"></span>
    <span class="f-bool" style="display:none;"><select class="f-in"><option value="1">inside</option><option value="0">outside</option></select></span>
    <button class="f-apply">Apply</button><button class="f-remove">&#xD7;</button>`;
  filtersBar.appendChild(row);
  filtersBar.style.display = "flex";
  const q = row.querySelector(".f-qty");
  const sync = () => {
    const coord = q.value === "ra" || q.value === "dec", isIn = isInQty(q.value);
    row.querySelector(".f-thresh").style.display = (coord || isIn) ? "none" : "";
    row.querySelector(".f-range").style.display = coord ? "" : "none";
    row.querySelector(".f-bool").style.display = isIn ? "" : "none";
  };
  q.addEventListener("change", sync);
  row.querySelector(".f-val").addEventListener("keyup", e => { if (e.key === "Enter") applyFilter(f, row); });
  row.querySelector(".f-apply").addEventListener("click", () => applyFilter(f, row));
  row.querySelector(".f-remove").addEventListener("click", () => {
    filters.splice(filters.indexOf(f), 1); row.remove();
    if (!filters.length) filtersBar.style.display = "none";
    updateHighlights();
  });
  sync();
}
function applyFilter(f, row) {
  f.qty = row.querySelector(".f-qty").value;
  if (isInQty(f.qty)) {
    f.inside = row.querySelector(".f-in").value === "1";
  } else if (f.qty === "ra" || f.qty === "dec") {
    f.lo = parseFloat(row.querySelector(".f-lo").value); f.hi = parseFloat(row.querySelector(".f-hi").value);
    if (isNaN(f.lo) || isNaN(f.hi)) return;
  } else {
    f.op = row.querySelector(".f-op").value; f.val = parseFloat(row.querySelector(".f-val").value);
    if (isNaN(f.val)) return;
  }
  f.active = true; row.classList.add("active");
  updateHighlights();
}
function passesFilter(i, f) {
  const c = CELLS[i];
  if (isInQty(f.qty)) return inSurvey(c, +f.qty.slice(2)) === f.inside;
  if (f.qty === "ra" || f.qty === "dec") {
    const v = f.qty === "ra" ? (c[0] + c[1])/2 : (c[2] + c[3])/2;
    return f.lo <= f.hi ? (v >= f.lo && v <= f.hi) : (v >= f.lo || v <= f.hi);   // RA range may wrap
  }
  const v = VALS[i][f.qty];
  return f.op === "gt" ? v > f.val : v < f.val;
}
function filterDesc(f) {
  if (isInQty(f.qty)) return (f.inside ? "In " : "Outside ") + SURVEYS[+f.qty.slice(2)].name;
  if (f.qty === "ra" || f.qty === "dec") return `${f.qty === "ra" ? "RA" : "Dec"} in [${f.lo}, ${f.hi}]`;
  return `${QTY_META[f.qty].label} ${f.op === "gt" ? ">" : "<"} ${f.val}`;
}
function updateHighlights() {
  const active = filtersEnabled ? filters.filter(f => f.active) : [];
  let count = 0, area = 0;
  for (let i = 0; i < CELLS.length; i++) {
    const e = cellEls[i]; if (!e) continue;
    const match = active.length > 0 && VALS[i].n > 0 && active.every(f => passesFilter(i, f));
    e.classList.toggle("highlighted", match);
    if (match) { count++; area += CELLS[i][4]; }
  }
  document.getElementById("sel-info").textContent = active.length
    ? `Highlighted: ${fmtInt(count)} cells, ${(area/3600).toFixed(2)} deg${SQ2} (${active.map(filterDesc).join(" AND ")})` : "";
}

// ============================================================
// Wire up controls
// ============================================================
function toggleBtn(id, g, getSet) {
  document.getElementById(id).addEventListener("click", () => {
    const on = getSet();
    if (g) g.style.display = on ? "" : "none";
    const b = document.getElementById(id);
    b.classList.toggle("overlay-on", on); b.classList.toggle("overlay-off", !on);
    applyView();
  });
}
toggleBtn("toggle-gal-btn", galG, () => (galVisible = !galVisible));
toggleBtn("toggle-ecl-btn", eclG, () => (eclVisible = !eclVisible));
toggleBtn("toggle-mk-btn",  null, () => (mkVisible = !mkVisible));
SURVEYS.forEach((s, k) => {
  const b = document.createElement("button");
  b.id = "toggle-survey-" + k; b.className = "survey-btn overlay-on"; b.style.setProperty("--c", s.color); b.title = `${s.title} (${s.area_deg2} deg2)`;
  b.innerHTML = `<span style="display:inline-block;width:10px;height:10px;background:${s.color};margin-right:5px;"></span>${esc(s.name)}`;
  document.getElementById("survey-btns").appendChild(b);
  let on = true;
  toggleBtn(b.id, surveyG[k], () => (on = !on));
});

qtySel.addEventListener("change", () => { updateColors(); updateHighlights(); });
logBox.addEventListener("change", updateColors);
for (const s of [selProg, selEtype, selFilt, selDith]) s.addEventListener("change", updateSelection);
selProg.addEventListener("change", () => { if (selProg.value !== "ALL") zoomToSelection(); });
document.getElementById("zoom-sel-btn").addEventListener("click", zoomToSelection);
document.getElementById("reset-view-btn").addEventListener("click", resetView);
document.getElementById("add-filter-btn").addEventListener("click", addFilter);
document.getElementById("toggle-filters-btn").addEventListener("click", () => {
  filtersEnabled = !filtersEnabled;
  const b = document.getElementById("toggle-filters-btn");
  b.textContent = filtersEnabled ? "Filters: ON" : "Filters: OFF";
  b.classList.toggle("off", !filtersEnabled);
  filtersBar.style.opacity = filtersEnabled ? "1" : "0.4";
  updateHighlights();
});
document.getElementById("clear-all-btn").addEventListener("click", () => {
  filters.length = 0; filtersBar.innerHTML = ""; filtersBar.style.display = "none"; updateHighlights();
});

if (NT) setTimeRange(0, NT - 1); else updateSelection();
applyView();
</script>
<script>
// When shown inside the website (an iframe), tell the page our content height so
// its frame grows to fit (no inner scrollbar). postMessage also works from file://.
(function () {
  if (window.parent === window) return;
  function send() {
    window.parent.postMessage({ type: 'rc-height', height: Math.ceil(document.body.getBoundingClientRect().height) }, '*');
  }
  window.addEventListener('load', send);
  if (window.ResizeObserver) new ResizeObserver(send).observe(document.body);
  else window.addEventListener('resize', send);
})();
</script>
<script>
/* == phone layout == : collapsible controls and colour-bar orientation */
(function () {
  const h = document.getElementById("header"), first = h && h.querySelector(".ctrl");
  if (first) {
    const b = document.createElement("button");
    b.id = "ctrl-toggle"; b.type = "button";
    const txt = () => { b.textContent = h.classList.contains("collapsed") ? "More options ▾" : "Fewer options ▴"; };
    h.classList.add("collapsed"); txt();
    b.addEventListener("click", () => { h.classList.toggle("collapsed"); txt(); });
    first.appendChild(b);
  }
  if (window.matchMedia) {
    const mq = window.matchMedia("(max-width: 600px)");
    const redo = () => { if (window._cbLast) drawColorbar.apply(null, window._cbLast); };
    if (mq.addEventListener) mq.addEventListener("change", redo); else if (mq.addListener) mq.addListener(redo);
  }
})();
</script>
</body>
</html>
'''
