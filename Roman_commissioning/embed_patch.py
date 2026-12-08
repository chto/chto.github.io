#!/usr/bin/env python3
"""Restyle roman_comm_footprint_L2.html to match the Roman Commissioning page.

Run after regenerating the footprint from footprint_viewer.ipynb:
    python3 embed_patch.py            # patches roman_comm_footprint_L2.html in place
Safe to run twice (it skips files that are already patched).

What it does
  * Cleaner, Apple-like controls (system font, rounded selects, pill buttons,
    dark "on" chips for overlays, soft info bar, floating colour bar / tooltip).
  * When shown inside the page (an iframe) it hides the duplicate title, lets
    the page grow to the map's natural 2:1 height and reports that height to
    the parent page, so the frame never needs a scrollbar.
  * Narrow-screen layout for phones.
Standalone ("Open full screen") keeps the full-window layout.
"""
import os, sys

MARK = "/* == site styling (embed_patch.py) == */"

HEAD_JS = """<script>if (window.parent !== window) document.documentElement.classList.add('embedded');</script>
"""

CSS = MARK + r"""
:root { --ink:#1d1d1f; --ink2:#6e6e73; --ink3:#86868b; --line:#e5e5ea; --fill:#f5f5f7;
        --blue:#0071e3; --blue-soft:rgba(0,113,227,.10); }
body { font-family:-apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", Arial, sans-serif;
       background:#fff; color:var(--ink); -webkit-font-smoothing:antialiased; }

#header { padding:16px 22px; gap:12px 22px; border-bottom:1px solid var(--line); }
#header h1 { font-size:20px; font-weight:600; letter-spacing:-.01em; color:var(--ink); }
.ctrl { font-size:14px; gap:8px; }
.ctrl label { color:var(--ink2); }

.ctrl select, .ctrl input[type=datetime-local] {
  -webkit-appearance:none; appearance:none; background-color:var(--fill); color:var(--ink);
  border:1px solid transparent; border-radius:10px; font-size:14px; font-family:inherit;
  padding:7px 12px; transition:border-color .15s, box-shadow .15s; }
.ctrl select { padding-right:30px; cursor:pointer;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M1 1l4 4 4-4' fill='none' stroke='%236e6e73' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
  background-repeat:no-repeat; background-position:right 11px center; }
.ctrl select:hover, .ctrl input[type=datetime-local]:hover { background-color:#ececf0; }
.ctrl select:focus, .ctrl input:focus, .filter-row select:focus, .filter-row input:focus {
  outline:none; border-color:var(--blue); box-shadow:0 0 0 3px rgba(0,113,227,.18); }
.ctrl input[type=checkbox] { accent-color:var(--blue); }

/* Buttons: soft blue by default, solid blue for the main action */
.ctrl button { background:var(--blue-soft); color:#0066cc; border:none; border-radius:999px;
  padding:7px 15px; font-size:14px; font-weight:500; font-family:inherit; transition:background .15s, color .15s; }
.ctrl button:hover { background:rgba(0,113,227,.16); }
#zoom-sel-btn { background:var(--blue); color:#fff; }
#zoom-sel-btn:hover { background:#0077ed; }

/* Overlay toggles as chips: dark = shown, grey = hidden */
.ctrl button.overlay-on  { background:var(--ink); color:#fff; }
.ctrl button.overlay-on:hover { background:#3a3a3c; }
.ctrl button.overlay-off { background:var(--fill); color:var(--ink3); }
.ctrl button.overlay-off:hover { background:#e8e8ed; }
.ctrl button.survey-btn.overlay-on  { background:#fff; color:var(--ink); border:1.5px solid var(--c); padding:5.5px 13.5px; }
.ctrl button.survey-btn.overlay-on:hover  { background:var(--fill); }
.ctrl button.survey-btn.overlay-off { background:var(--fill); color:var(--ink3); border:1.5px solid transparent; padding:5.5px 13.5px; }
.ctrl button.survey-btn.overlay-off:hover { background:#e8e8ed; }
.ctrl button.survey-btn span { border-radius:2px; }
#toggle-filters-btn { background:var(--fill) !important; color:var(--ink) !important; }
#toggle-filters-btn:hover { background:#e8e8ed !important; }
#clear-all-btn { background:transparent !important; color:#d70015 !important; box-shadow:inset 0 0 0 1px rgba(215,0,21,.28); }
#clear-all-btn:hover { background:rgba(215,0,21,.06) !important; }

#filters-bar { background:#fff; border-bottom:1px solid var(--line); padding:10px 22px; gap:8px; }
.filter-row { background:var(--fill); border:1px solid var(--line); border-radius:12px; padding:6px 10px; font-size:14px; gap:6px; }
.filter-row select, .filter-row input { border:1px solid var(--line); border-radius:8px; padding:4px 8px; font-family:inherit; }
.filter-row button { border-radius:999px; padding:4px 12px; font-family:inherit; }
.filter-row .f-apply  { background:var(--blue); }
.filter-row .f-remove { background:#e8e8ed; color:var(--ink); }
.filter-row.active    { border-color:var(--blue); background:#eef5ff; }

#info-bar { background:var(--fill); color:var(--ink2); font-size:13.5px; padding:9px 22px; border-bottom:1px solid var(--line); }
#info-bar b { color:var(--ink); font-weight:600; }
#hint { color:var(--ink3); }
#sel-info { color:#d70015 !important; }

#timeline-wrap { border-bottom:1px solid var(--line); padding:4px 22px 0; }
#tl-caption { color:var(--ink2); }

#colorbar-container { background:rgba(255,255,255,.88); border-radius:14px; padding:10px 12px;
  box-shadow:0 4px 24px rgba(0,0,0,.08); -webkit-backdrop-filter:blur(10px); backdrop-filter:blur(10px); }
#cb-title { color:var(--ink); font-weight:600; font-size:13px; }
#colorbar-canvas { border:none; border-radius:5px; }

#tooltip { border:none; border-radius:14px; padding:14px 18px; background:rgba(255,255,255,.97);
  box-shadow:0 12px 40px rgba(0,0,0,.18), 0 0 0 1px rgba(0,0,0,.04); }
#tooltip .tt-title { color:var(--ink); }
#tooltip .tt-meta  { color:var(--ink2); }
#tooltip tr.cur td { background:#eef5ff; }

/* Inside the page: no duplicate title, natural 2:1 map height, page sizes the frame */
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
"""

TAIL_JS = """<script>
// embed_patch.py: tell the parent page our content height so its iframe grows
// to fit (no inner scrollbar). postMessage also works from file://.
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
"""

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "roman_comm_footprint_L2.html")
    s = open(path, encoding="utf-8").read()
    if MARK in s:
        print("already patched:", path); return
    for tag in ("<style>", "</style>", "</body>"):
        assert s.count(tag) == 1, f"expected exactly one {tag} in {path}"
    s = s.replace("<style>", HEAD_JS + "<style>")
    s = s.replace("</style>", CSS + "</style>")
    s = s.replace("</body>", TAIL_JS + "</body>")
    open(path, "w", encoding="utf-8").write(s)
    print("patched:", path)

if __name__ == "__main__":
    main()
