#!/usr/bin/env python3
"""Compile a verified JSON lesson spec into a self-contained offline HTML Artifact.

Usage:
    python3 scripts/build_artifact.py lessons/my-lesson.json -o lessons/my-lesson.html

Zero external dependencies (Python 3 stdlib only). The generated HTML file is
100% self-contained, offline-first, CSP-safe (zero external CDN requests),
responsive down to 390 px mobile width, dark-mode capable, and compatible with
Claude Artifacts, Antigravity HTML Artifacts, and scripts/artifact_studio.py.
"""
import argparse
import html
import json
import os
import sys


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{
  --bg:#f2f4fa;
  --card:#ffffff;
  --scr:#fafbfe;
  --panel:#f5f7fc;
  --fg:#182030;
  --muted:#5a657a;
  --line:#d6dce9;
  --grid:#e6ebf4;
  --ln:#2563eb;
  --tan:#d97706;
  --ok:#15803d;
  --bad:#dc2626;
  --bar:#d0263f;
  --chip:#eaeffc;
  --paper:#fffef9;
  --paper-line:#dbe6f6;
  --ui:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  --math:"Cambria Math","STIX Two Math","Times New Roman",Georgia,serif;
  --mono:ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#0d1118;
    --card:#161c28;
    --scr:#111724;
    --panel:#1b2232;
    --fg:#eaf0fa;
    --muted:#9aa7bf;
    --line:#2b3448;
    --grid:#20283a;
    --ln:#6ea0ff;
    --tan:#ffa94d;
    --ok:#4ade80;
    --bad:#ff6b6b;
    --bar:#ff5c7a;
    --chip:#222b40;
    --paper:#141a26;
    --paper-line:#243047;
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#0d1118;
  --card:#161c28;
  --scr:#111724;
  --panel:#1b2232;
  --fg:#eaf0fa;
  --muted:#9aa7bf;
  --line:#2b3448;
  --grid:#20283a;
  --ln:#6ea0ff;
  --tan:#ffa94d;
  --ok:#4ade80;
  --bad:#ff6b6b;
  --bar:#ff5c7a;
  --chip:#222b40;
  --paper:#141a26;
  --paper-line:#243047;
  color-scheme:dark;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{
  margin:0;
  background:var(--bg);
  color:var(--fg);
  font-family:var(--ui);
  font-size:15px;
  line-height:1.48;
}
.app{
  max-width:980px;
  margin:0 auto;
  padding:14px 14px 36px;
  display:flex;
  flex-direction:column;
  gap:14px;
}
.app.mode-widget{max-width:680px}
.topbar{
  display:flex;
  flex-wrap:wrap;
  justify-content:space-between;
  align-items:flex-start;
  gap:10px;
}
.title-col{flex:1;min-width:220px}
.badges{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px}
.badge{
  display:inline-flex;
  align-items:center;
  gap:5px;
  font-size:.72rem;
  font-weight:700;
  letter-spacing:.04em;
  text-transform:uppercase;
  padding:3px 9px;
  border-radius:999px;
  background:var(--chip);
  color:var(--ln);
}
.badge.mode{background:color-mix(in srgb,var(--bar) 15%,var(--card));color:var(--bar)}
.badge.ok{background:color-mix(in srgb,var(--ok) 15%,var(--card));color:var(--ok)}
.badge.warn{background:color-mix(in srgb,var(--tan) 16%,var(--card));color:var(--tan)}
.badge.err{background:color-mix(in srgb,var(--bad) 15%,var(--card));color:var(--bad)}
h1{font-size:1.28rem;margin:0;line-height:1.25;text-wrap:balance}
.sub{color:var(--muted);margin:3px 0 0;font-size:.9rem}
.obj{
  margin:6px 0 0;
  font-size:.84rem;
  color:var(--muted);
  border-left:3px solid var(--ln);
  padding-left:8px;
}
.top-actions{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
button{
  font:inherit;
  font-weight:600;
  font-size:.86rem;
  border-radius:10px;
  border:1px solid var(--line);
  background:var(--card);
  color:var(--fg);
  cursor:pointer;
  touch-action:manipulation;
  min-height:40px;
  padding:6px 12px;
  transition:border-color .15s,background .15s,transform .08s;
}
button:hover{border-color:var(--ln)}
button:active{transform:scale(.98)}
button:focus-visible{outline:2px solid var(--ln);outline-offset:2px}
button.main{background:var(--bar);border-color:var(--bar);color:#fff;min-width:5.4em;font-weight:700}
button.main:hover{filter:brightness(1.06)}
button.small{min-height:34px;padding:4px 10px;font-size:.78rem}
button.on{border-color:var(--bar);background:color-mix(in srgb,var(--bar) 12%,var(--card));color:var(--fg)}

.card{
  background:var(--card);
  border:1px solid var(--line);
  border-radius:16px;
  overflow:hidden;
  box-shadow:0 2px 10px rgba(0,0,0,.04);
}
.shelf{
  display:flex;
  flex-wrap:wrap;
  gap:8px;
  padding:10px 14px;
  background:var(--panel);
  border-bottom:1px solid var(--line);
  align-items:center;
}
.shelf-title{
  font-size:.72rem;
  font-weight:700;
  text-transform:uppercase;
  letter-spacing:.05em;
  color:var(--muted);
  margin-right:4px;
}
.shelf-item{
  display:inline-flex;
  align-items:center;
  gap:6px;
  padding:4px 10px;
  border-radius:10px;
  background:var(--card);
  border:1px solid var(--line);
  font-size:.84rem;
}
.shelf-item .slbl{color:var(--muted);font-size:.76rem;font-weight:700}

/* Main player screen */
.screen{background:var(--scr);position:relative;padding:12px 0 0}
.split-grid{display:grid;grid-template-columns:1fr;gap:0}
@media (min-width:860px){
  .app.mode-ultra .split-grid{
    grid-template-columns:1.12fr .88fr;
    align-items:stretch;
  }
  .app.mode-ultra .visual-pane{
    border-top:none;
    border-left:1px dashed var(--line);
    display:flex;
    flex-direction:column;
    justify-content:center;
  }
}
@media (max-width:859px){
  .app.mode-ultra .split-grid{display:flex;flex-direction:column-reverse}
  .app.mode-ultra .visual-pane{border-top:none;border-bottom:1px dashed var(--line)}
}
.work-pane{display:flex;flex-direction:column;min-width:0;padding-bottom:6px}
.chip{
  display:inline-block;
  align-self:flex-start;
  margin:0 14px 4px;
  font-size:.72rem;
  font-weight:700;
  letter-spacing:.05em;
  text-transform:uppercase;
  color:var(--muted);
  background:var(--chip);
  border-radius:999px;
  padding:3px 10px;
}
.txt{position:relative;margin:0 14px}
.txt .tl{
  position:absolute;
  inset:0;
  display:flex;
  align-items:center;
  justify-content:center;
  text-align:center;
  opacity:0;
  visibility:hidden;
  padding:2px 4px;
}
#say{min-height:56px;font-weight:700;font-size:.98rem}
#note{min-height:60px;font-size:.86rem;color:var(--muted);margin-top:4px}
#note .tl{
  background:color-mix(in srgb,var(--tan) 10%,transparent);
  border:1px solid color-mix(in srgb,var(--tan) 25%,transparent);
  border-radius:12px;
  padding:6px 12px;
}

/* Equation morph stage */
.stage{
  position:relative;
  height:186px;
  overflow:hidden;
  font-size:clamp(17px,4vw,23px);
  margin:4px 0;
}
.layer{
  position:absolute;
  inset:0;
  display:flex;
  align-items:center;
  justify-content:center;
  padding:10px 14px;
  visibility:hidden;
  pointer-events:none;
}
.layer .row{
  display:flex;
  flex-wrap:wrap;
  justify-content:center;
  align-items:center;
  gap:4px 5px;
  max-width:100%;
}
.layer .row>.brk{flex-basis:100%;height:10px}
.tok{
  display:inline-flex;
  align-items:center;
  padding:3px 5px;
  border-radius:8px;
  white-space:nowrap;
}
.fr{display:inline-flex;flex-direction:column;align-items:center;margin:0 4px;vertical-align:middle}
.fr .num,.fr .den{display:flex;align-items:center;justify-content:center;gap:2px;padding:0 3px}
.fr .bar{align-self:stretch;height:2px;margin:2px 0;background:currentColor;border-radius:1px}
.vis{
  position:absolute;
  left:0;
  top:0;
  will-change:transform,opacity;
  transform-origin:center;
  display:inline-flex;
  align-items:center;
  padding:3px 5px;
  border-radius:8px;
  white-space:nowrap;
}
.vis.barv{padding:0;height:2px;background:var(--fg);border-radius:1px}
.vis .stk{
  position:absolute;
  left:-2px;
  right:-2px;
  top:50%;
  height:3px;
  margin-top:-1.5px;
  background:var(--bad);
  border-radius:2px;
  transform-origin:left;
  transform:scaleX(0) rotate(-7deg);
}
#ov{
  position:absolute;
  inset:0;
  width:100%;
  height:100%;
  pointer-events:none;
  overflow:visible;
  z-index:5;
}
.c-ok{color:var(--ok)}
.c-bad{color:var(--bad)}
.c-ln{color:var(--ln)}
.c-tan{color:var(--tan)}
.c-mut{color:var(--muted);font-size:.82em}
.c-ans{
  color:var(--ok);
  background:color-mix(in srgb,var(--ok) 18%,transparent);
  border:1.5px solid color-mix(in srgb,var(--ok) 55%,transparent);
  font-weight:700;
}
.c-shelf{
  color:var(--ln);
  background:color-mix(in srgb,var(--ln) 12%,transparent);
}

/* Offline math typesetting */
.m{font-family:var(--math);letter-spacing:.01em}
.m var{font-style:italic}
.m .fn{font-style:normal}
.m .mfrac{
  display:inline-flex;
  flex-direction:column;
  align-items:center;
  vertical-align:middle;
  margin:0 2px;
  font-size:.88em;
  line-height:1.1;
}
.m .mnum{padding:0 3px 1px;border-bottom:1.5px solid currentColor}
.m .mden{padding:1px 3px 0}
.m sup,.m sub{font-size:.72em;line-height:0}
.m .msqrt{display:inline-flex;align-items:center}
.m .mrad{border-top:1.5px solid currentColor;padding:0 3px;margin-left:1px}
.m .mvec{display:inline-block;border-top:1.5px solid currentColor;line-height:1.05;padding-top:1px}

/* Visual pane */
.visual-pane{
  position:relative;
  border-top:1px dashed var(--line);
  padding:8px;
  background:var(--scr);
  min-width:0;
}
.visual-svg{display:block;width:100%;height:auto;aspect-ratio:400/245}
.ro{
  position:absolute;
  right:12px;
  bottom:12px;
  font-size:.78rem;
  font-weight:700;
  line-height:1.35;
  background:color-mix(in srgb,var(--card) 90%,transparent);
  border:1px solid var(--line);
  border-radius:10px;
  padding:5px 9px;
  font-variant-numeric:tabular-nums;
  pointer-events:none;
  max-width:74%;
}
.mem-grid{display:grid;grid-template-columns:1fr;gap:8px;padding:6px;font-family:var(--mono);font-size:.8rem}
@media (min-width:520px){.mem-grid{grid-template-columns:1.2fr .8fr}}
.code-box,.var-box{
  background:var(--panel);
  border:1px solid var(--line);
  border-radius:10px;
  padding:8px;
  overflow-x:auto;
}
.code-ln{display:flex;gap:8px;padding:2px 6px;border-radius:6px;white-space:pre}
.code-ln.act{background:color-mix(in srgb,var(--tan) 22%,transparent);font-weight:700}
.code-ln .lnno{color:var(--muted);min-width:1.6em;text-align:right}
.var-item{
  display:flex;
  justify-content:space-between;
  gap:8px;
  padding:5px 8px;
  border-radius:8px;
  border:1px solid var(--line);
  background:var(--card);
  margin-bottom:6px;
}
.var-item.chg{border-color:var(--ok);background:color-mix(in srgb,var(--ok) 12%,var(--card))}

/* Player controls */
.player{border-top:1px solid var(--line);padding:10px 14px 12px;background:var(--panel)}
.scrub{position:relative;height:30px}
.ticks{position:absolute;left:0;right:0;top:4px;height:6px;pointer-events:none}
.ticks i{
  position:absolute;
  top:0;
  width:3px;
  height:7px;
  background:var(--muted);
  border-radius:1px;
  transform:translateX(-1px);
}
#sc{
  position:absolute;
  left:0;
  right:0;
  top:8px;
  width:100%;
  margin:0;
  height:22px;
  accent-color:var(--bar);
  touch-action:none;
}
.pbar{
  display:flex;
  flex-wrap:wrap;
  gap:8px;
  align-items:center;
  margin-top:6px;
}
.pbar .spacer{flex:1;min-width:12px}
.chapname{
  font-size:.86rem;
  font-weight:700;
  color:var(--muted);
  white-space:nowrap;
  overflow:hidden;
  text-overflow:ellipsis;
  max-width:260px;
}
.time{font-variant-numeric:tabular-nums;font-weight:700;font-size:.88rem}
.puzzle-banner{
  display:none;
  margin:8px 14px 0;
  padding:10px 12px;
  border-radius:12px;
  border:1.5px solid var(--tan);
  background:color-mix(in srgb,var(--tan) 12%,var(--card));
  align-items:center;
  justify-content:space-between;
  gap:10px;
  flex-wrap:wrap;
}
.puzzle-banner.show{display:flex}

/* Tabs */
.tabs{
  display:flex;
  gap:6px;
  overflow-x:auto;
  padding:10px 14px;
  border-bottom:1px solid var(--line);
  background:var(--panel);
}
.tabs button{white-space:nowrap;min-height:38px}
.tab-panel{display:none;padding:14px}
.tab-panel.active{display:block}

/* Chapters */
.chaps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px}
.chaps button{text-align:left;display:flex;gap:10px;align-items:center;min-height:44px}
.chaps button b{font-variant-numeric:tabular-nums;color:var(--bar);min-width:2.8em}

/* Puzzles & Quiz */
.puz-card,.q-card{
  border:1px solid var(--line);
  border-radius:14px;
  padding:14px;
  background:var(--scr);
  margin-bottom:12px;
}
.puz-eq{text-align:center;font-size:1.18rem;margin:10px 0 12px}
.opts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px}
.opt{
  text-align:center;
  padding:12px 10px;
  min-height:48px;
  border:2px solid var(--line);
  border-radius:12px;
  background:var(--card);
}
.opt.good{border-color:var(--ok);background:color-mix(in srgb,var(--ok) 14%,var(--card))}
.opt.bad{border-color:var(--bad);background:color-mix(in srgb,var(--bad) 12%,var(--card))}
.fb{
  margin-top:10px;
  padding:10px 12px;
  border-radius:10px;
  font-size:.9rem;
  display:none;
}
.fb.show{display:block}
.fb.good{background:color-mix(in srgb,var(--ok) 14%,var(--card));border:1px solid var(--ok)}
.fb.bad{background:color-mix(in srgb,var(--bad) 12%,var(--card));border:1px solid var(--bad)}

/* Explore Lab */
.lab-grid{display:grid;grid-template-columns:1fr;gap:14px}
@media (min-width:780px){.lab-grid{grid-template-columns:1.15fr .85fr}}
.slider-row{
  display:flex;
  flex-direction:column;
  gap:4px;
  margin-bottom:10px;
  padding:8px 10px;
  border-radius:10px;
  border:1px solid var(--line);
  background:var(--scr);
}
.slider-head{display:flex;justify-content:space-between;font-weight:700;font-size:.86rem}
.slider-row input[type="range"]{width:100%;accent-color:var(--ln);height:24px}
.cases{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.peek-box{
  margin-top:10px;
  padding:10px 12px;
  border-radius:10px;
  border:1px dashed var(--tan);
  background:color-mix(in srgb,var(--tan) 8%,var(--card));
}

/* Notebook */
.notebook{
  background:var(--paper);
  border:1px solid var(--line);
  border-radius:14px;
  padding:16px 16px 16px 26px;
  background-image:repeating-linear-gradient(
    to bottom,
    transparent 0,
    transparent 33px,
    var(--paper-line) 33px,
    var(--paper-line) 34px
  );
  position:relative;
}
.notebook::before{
  content:"";
  position:absolute;
  top:0;
  bottom:0;
  left:14px;
  width:2px;
  background:color-mix(in srgb,var(--bad) 45%,transparent);
}
.nb-line{
  padding:8px 10px;
  margin-bottom:10px;
  border-radius:10px;
  background:color-mix(in srgb,var(--card) 85%,transparent);
  border:1px solid var(--line);
}
.nb-line.ok{border-left:4px solid var(--ok)}
.nb-line.bad{border-left:4px solid var(--bad)}
.nb-line.next{border:2px dashed var(--ok);background:color-mix(in srgb,var(--ok) 8%,var(--card))}
.nb-strike{text-decoration:line-through;text-decoration-color:var(--bad);text-decoration-thickness:2px;opacity:.82}
.nb-fix{
  margin-top:6px;
  padding:6px 10px;
  border:1.5px dashed var(--ok);
  border-radius:8px;
  background:color-mix(in srgb,var(--ok) 10%,var(--card));
}
.nb-why{margin-top:4px;font-size:.82rem;color:var(--muted);font-style:italic}

/* Summary / Unaided footer */
.unaided{
  padding:14px 16px;
  border-left:4px solid var(--ok);
  background:color-mix(in srgb,var(--ok) 8%,var(--card));
}
.unaided h3{margin:0 0 6px;font-size:1rem}
.conf-row{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:10px}
.copy-msg{font-size:.82rem;color:var(--ok);font-weight:700}
</style>
</head>
<body>
<div class="app" id="app">
  <header class="topbar">
    <div class="title-col">
      <div class="badges" id="badges"></div>
      <h1 id="title"></h1>
      <p class="sub" id="subtitle"></p>
      <p class="obj" id="objective" style="display:none"></p>
    </div>
    <div class="top-actions">
      <button type="button" class="small" id="btnMotion" title="Toggle static step mode">Motion: Auto</button>
      <button type="button" class="small" id="btnTheme" title="Switch light or dark theme">Theme: Auto</button>
    </div>
  </header>

  <section class="card" aria-label="Interactive lesson player">
    <div class="shelf" id="shelf" style="display:none"></div>
    <div class="screen">
      <div class="split-grid">
        <div class="work-pane">
          <span class="chip" id="chip"></span>
          <div class="txt" id="say"></div>
          <div class="stage" id="stage"></div>
          <div class="txt" id="note"></div>
        </div>
        <div class="visual-pane" id="visualPane">
          <svg class="visual-svg" id="gr" viewBox="0 0 400 245" role="img" aria-label="Synced lesson visual"></svg>
          <div id="memView" style="display:none"></div>
          <div class="ro" id="ro" style="display:none"></div>
        </div>
      </div>
      <div class="puzzle-banner" id="puzBanner">
        <span id="puzBannerText"><b>Checkpoint puzzle:</b> predict the next step before continuing.</span>
        <button type="button" class="small main" id="btnOpenPuzzle">Open Puzzle</button>
      </div>
    </div>
    <div class="player">
      <div class="scrub">
        <div class="ticks" id="ticks"></div>
        <input type="range" id="sc" min="0" max="100" step="0.01" value="0" aria-label="Timeline position">
      </div>
      <div class="pbar">
        <button type="button" class="main" id="pp">Play</button>
        <button type="button" id="prevStep" aria-label="Previous step">Prev</button>
        <button type="button" id="nextStep" aria-label="Next step">Next</button>
        <button type="button" id="spd" aria-label="Playback speed">1x</button>
        <span class="chapname" id="cn"></span>
        <span class="spacer"></span>
        <span class="time" id="tm">0:00 / 0:00</span>
      </div>
    </div>
  </section>

  <section class="card" id="workbenchCard">
    <div class="tabs" id="tabs" role="tablist"></div>
    <div id="tabPanels"></div>
  </section>

  <section class="card unaided" id="unaidedCard" style="display:none">
    <h3>Your turn (unaided check)</h3>
    <p id="unaidedText" style="margin:0"></p>
  </section>
</div>

<script>
const SPEC = __SPEC_JSON__;

(function(){
  const esc = s => String(s == null ? '' : s)
    .replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');

  // Lightweight zero-CDN offline TeX-to-HTML math renderer
  const SYMS = {
    '\\alpha':'\u03b1','\\beta':'\u03b2','\\gamma':'\u03b3','\\delta':'\u03b4',
    '\\epsilon':'\u03b5','\\theta':'\u03b8','\\lambda':'\u03bb','\\mu':'\u03bc',
    '\\pi':'\u03c0','\\rho':'\u03c1','\\sigma':'\u03c3','\\tau':'\u03c4',
    '\\phi':'\u03c6','\\omega':'\u03c9','\\Delta':'\u0394','\\Sigma':'\u03a3',
    '\\Omega':'\u03a9','\\Pi':'\u03a0','\\infty':'\u221e','\\partial':'\u2202',
    '\\int':'\u222b','\\sum':'\u2211','\\prod':'\u220f','\\pm':'\u00b1',
    '\\mp':'\u2213','\\cdot':'\u00b7','\\times':'\u00d7','\\div':'\u00f7',
    '\\le':'\u2264','\\leq':'\u2264','\\ge':'\u2265','\\geq':'\u2265',
    '\\neq':'\u2260','\\approx':'\u2248','\\to':'\u2192','\\rightarrow':'\u2192',
    '\\Rightarrow':'\u21d2','\\leftrightarrow':'\u2194','\\in':'\u2208',
    '\\subset':'\u2282','\\forall':'\u2200','\\exists':'\u2203','\\nabla':'\u2207',
    '\\quad':'\u2003','\\qquad':'\u2003\u2003','\\ ':'\u00a0','\\,':'\u2009',
    '\\left':'','\\right':'','\\{':'{','\\}':'}'
  };
  const FUNCS = new Set(['sin','cos','tan','sec','csc','cot','ln','log','exp','lim','det','rank','max','min']);

  function readGroup(src, i){
    while(i < src.length && src[i] === ' ') i++;
    if(i >= src.length) return ['', i];
    if(src[i] === '{'){
      let depth = 0, start = i + 1;
      for(let j = i; j < src.length; j++){
        if(src[j] === '{') depth++;
        else if(src[j] === '}'){
          depth--;
          if(depth === 0) return [src.slice(start, j), j + 1];
        }
      }
      return [src.slice(start), src.length];
    }
    if(src[i] === '\\'){
      let j = i + 1;
      while(j < src.length && /[A-Za-z]/.test(src[j])) j++;
      if(j === i + 1 && j < src.length) j++;
      return [src.slice(i, j), j];
    }
    return [src[i], i + 1];
  }

  function renderTexInner(src){
    let out = '', i = 0;
    while(i < src.length){
      const ch = src[i];
      if(ch === '\\'){
        let j = i + 1;
        while(j < src.length && /[A-Za-z]/.test(src[j])) j++;
        const cmd = j > i + 1 ? src.slice(i, j) : src.slice(i, i + 2);
        const nextIdx = j > i + 1 ? j : i + 2;
        if(cmd === '\\frac'){
          const [a, i1] = readGroup(src, nextIdx);
          const [b, i2] = readGroup(src, i1);
          out += `<span class="mfrac"><span class="mnum">${renderTexInner(a)}</span><span class="mden">${renderTexInner(b)}</span></span>`;
          i = i2; continue;
        }
        if(cmd === '\\sqrt'){
          const [a, i1] = readGroup(src, nextIdx);
          out += `<span class="msqrt">\u221a<span class="mrad">${renderTexInner(a)}</span></span>`;
          i = i1; continue;
        }
        if(cmd === '\\text' || cmd === '\\mathrm'){
          const [a, i1] = readGroup(src, nextIdx);
          out += `<span class="fn">${esc(a)}</span>`;
          i = i1; continue;
        }
        if(cmd === '\\vec'){
          const [a, i1] = readGroup(src, nextIdx);
          out += `<span class="mvec">${renderTexInner(a)}</span>`;
          i = i1; continue;
        }
        const bare = cmd.slice(1);
        if(FUNCS.has(bare)){
          out += `<span class="fn">${bare}</span>`;
          i = nextIdx; continue;
        }
        if(SYMS[cmd] !== undefined){
          out += SYMS[cmd];
          i = nextIdx; continue;
        }
        out += esc(bare);
        i = nextIdx; continue;
      }
      if(ch === '^'){
        const [a, i1] = readGroup(src, i + 1);
        out += `<sup>${renderTexInner(a)}</sup>`;
        i = i1; continue;
      }
      if(ch === '_'){
        const [a, i1] = readGroup(src, i + 1);
        out += `<sub>${renderTexInner(a)}</sub>`;
        i = i1; continue;
      }
      if(ch === '-'){ out += '\u2212'; i++; continue; }
      if(/[A-Za-z]/.test(ch)){
        let j = i;
        while(j < src.length && /[A-Za-z]/.test(src[j])) j++;
        const word = src.slice(i, j);
        if(FUNCS.has(word)) out += `<span class="fn">${word}</span>`;
        else if(word.length === 1) out += `<var>${word}</var>`;
        else out += `<span class="fn">${esc(word)}</span>`;
        i = j; continue;
      }
      if(ch === '{' || ch === '}'){ i++; continue; }
      out += esc(ch);
      i++;
    }
    return out;
  }

  function renderMath(tex){
    return `<span class="m">${renderTexInner(String(tex == null ? '' : tex))}</span>`;
  }

  // Safe numeric expression evaluator for verified curve/derivative strings
  function evalExpr(expr, x, params){
    try{
      const fn = new Function('x','p','Math',`return (${expr});`);
      const v = fn(x, params || {}, Math);
      return Number.isFinite(v) ? v : NaN;
    }catch(_e){
      return NaN;
    }
  }

  // Setup header & mode
  const appEl = document.getElementById('app');
  const mode = (SPEC.mode || 'widget').toLowerCase();
  appEl.classList.add('mode-' + mode);
  document.getElementById('title').textContent = SPEC.title || 'Interactive Lesson Artifact';
  document.getElementById('subtitle').textContent = SPEC.subtitle || '';
  if(SPEC.objective){
    const o = document.getElementById('objective');
    o.style.display = 'block';
    o.textContent = 'Objective: ' + SPEC.objective;
  }
  const badges = document.getElementById('badges');
  if(SPEC.subject) badges.innerHTML += `<span class="badge">${esc(SPEC.subject)}</span>`;
  badges.innerHTML += `<span class="badge mode">${esc(mode.toUpperCase())} ARTIFACT</span>`;
  badges.innerHTML += `<span class="badge ok">OFFLINE READY</span>`;

  if(SPEC.shelf && SPEC.shelf.length){
    const sh = document.getElementById('shelf');
    sh.style.display = 'flex';
    sh.innerHTML = '<span class="shelf-title">Rule Shelf</span>' + SPEC.shelf.map(s =>
      `<span class="shelf-item"><span class="slbl">${esc(s.label)}:</span> ${renderMath(s.tex)}</span>`
    ).join('');
  }

  if(SPEC.unaided_prompt){
    document.getElementById('unaidedCard').style.display = 'block';
    document.getElementById('unaidedText').textContent = SPEC.unaided_prompt;
  }

  // Theme & reduced motion controls
  const root = document.documentElement;
  let themeState = 'auto';
  const btnTheme = document.getElementById('btnTheme');
  function applyTheme(t){
    themeState = t;
    if(t === 'light' || t === 'dark') root.setAttribute('data-theme', t);
    else root.removeAttribute('data-theme');
    btnTheme.textContent = 'Theme: ' + t[0].toUpperCase() + t.slice(1);
  }
  btnTheme.onclick = () => applyTheme(themeState === 'auto' ? 'dark' : themeState === 'dark' ? 'light' : 'auto');
  window.addEventListener('message', ev => {
    if(ev.data && ev.data.type === 'artifact-theme') applyTheme(ev.data.theme || 'auto');
  });

  const mediaReduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  let reducedMotion = !!(mediaReduce && mediaReduce.matches);
  const btnMotion = document.getElementById('btnMotion');
  function syncMotionBtn(){
    btnMotion.textContent = reducedMotion ? 'Motion: Step Only' : 'Motion: Smooth';
    btnMotion.classList.toggle('on', reducedMotion);
  }
  syncMotionBtn();
  btnMotion.onclick = () => { reducedMotion = !reducedMotion; syncMotionBtn(); render(T); };

  // Flatten chapters -> frames
  const TR = 1.6;
  const chapters = SPEC.chapters || [];
  const frames = [];
  let cursor = 0;
  chapters.forEach((ch, ci) => {
    ch.start = cursor;
    (ch.frames || []).forEach((f, fi) => {
      const dur = (frames.length ? TR : 0) + (f.hold || 5.5);
      frames.push({
        ...f,
        ci,
        fi,
        chName: ch.name || ('Chapter ' + (ci + 1)),
        start: cursor,
        dur,
        end: cursor + dur
      });
      cursor += dur;
    });
    ch.end = cursor;
  });
  const TOTAL = Math.max(0.1, cursor);

  // Build equation stage hidden measurement layers + visible tokens
  const stage = document.getElementById('stage');
  const sayBox = document.getElementById('say');
  const noteBox = document.getElementById('note');
  const layers = [];
  const sayEls = [];
  const noteEls = [];
  const visMap = new Map();

  function buildTokensHtml(items){
    return (items || []).map(it => {
      if(it.br) return '<span class="brk"></span>';
      if(it.frac){
        return `<span class="fr" data-frid="${esc(it.id)}">` +
          `<span class="num">${buildTokensHtml(it.top)}</span>` +
          `<span class="bar" data-id="${esc(it.id)}__bar"></span>` +
          `<span class="den">${buildTokensHtml(it.bot)}</span></span>`;
      }
      return `<span class="tok ${esc(it.cls || '')}" data-id="${esc(it.id)}">${renderMath(it.tex)}</span>`;
    }).join('');
  }

  function collectTokens(items, out){
    (items || []).forEach(it => {
      if(it.br) return;
      if(it.frac){
        collectTokens(it.top, out);
        out.push({id: it.id + '__bar', bar: true});
        collectTokens(it.bot, out);
      } else {
        out.push(it);
      }
    });
  }

  frames.forEach((f, idx) => {
    const lay = document.createElement('div');
    lay.className = 'layer';
    lay.innerHTML = `<div class="row">${buildTokensHtml(f.row)}</div>`;
    stage.appendChild(lay);
    layers.push(lay);

    const sEl = document.createElement('div');
    sEl.className = 'tl';
    sEl.textContent = f.say || '';
    sayBox.appendChild(sEl);
    sayEls.push(sEl);

    const nEl = document.createElement('div');
    nEl.className = 'tl';
    nEl.textContent = f.note || '';
    noteBox.appendChild(nEl);
    noteEls.push(nEl);

    const list = [];
    collectTokens(f.row, list);
    f._tokList = list;
    list.forEach(tok => {
      const key = tok.id + '::' + (tok.bar ? 'BAR' : (tok.tex || '') + '::' + (tok.cls || ''));
      if(!visMap.has(key)){
        const v = document.createElement('div');
        v.className = 'vis ' + (tok.bar ? 'barv' : (tok.cls || ''));
        if(!tok.bar){
          v.innerHTML = renderMath(tok.tex) + '<span class="stk"></span>';
        }
        v.style.opacity = '0';
        stage.appendChild(v);
        visMap.set(key, v);
      }
      tok._key = key;
    });
  });

  const ov = document.createElementNS('http://www.w3.org/2000/svg','svg');
  ov.id = 'ov';
  stage.appendChild(ov);

  let boxes = [];
  function measureAll(){
    const sr = stage.getBoundingClientRect();
    boxes = layers.map(lay => {
      const m = {};
      lay.querySelectorAll('[data-id]').forEach(el => {
        const r = el.getBoundingClientRect();
        m[el.getAttribute('data-id')] = {
          x: r.left - sr.left,
          y: r.top - sr.top,
          w: r.width,
          h: r.height
        };
      });
      return m;
    });
  }

  const clamp = v => Math.max(0, Math.min(1, v));
  const ease = p => p < 0.5 ? 2*p*p : 1 - Math.pow(-2*p + 2, 2)/2;
  const lerp = (a,b,p) => a + (b - a)*p;

  function drawPointers(f, alpha){
    ov.innerHTML = '';
    if(!f.pointers || !f.pointers.length || alpha <= 0.01) return;
    const bmap = boxes[frames.indexOf(f)] || {};
    const sw = stage.clientWidth || 400;
    const colorMap = {orange:'var(--tan)', blue:'var(--ln)', green:'var(--ok)', red:'var(--bad)'};
    const ns = 'http://www.w3.org/2000/svg';
    const g = document.createElementNS(ns, 'g');
    g.setAttribute('opacity', alpha.toFixed(3));
    const defs = document.createElementNS(ns, 'defs');
    Object.entries(colorMap).forEach(([k, cssCol]) => {
      const mk = document.createElementNS(ns, 'marker');
      mk.setAttribute('id', 'arr-' + k);
      mk.setAttribute('viewBox', '0 0 10 10');
      mk.setAttribute('refX', '8');
      mk.setAttribute('refY', '5');
      mk.setAttribute('markerWidth', '6');
      mk.setAttribute('markerHeight', '6');
      mk.setAttribute('orient', 'auto-start-reverse');
      const p = document.createElementNS(ns, 'path');
      p.setAttribute('d', 'M 0 1 L 10 5 L 0 9 z');
      p.setAttribute('fill', cssCol);
      mk.appendChild(p);
      defs.appendChild(mk);
    });
    ov.appendChild(defs);

    f.pointers.forEach(pt => {
      const ck = pt.color || 'orange';
      const col = colorMap[ck] || 'var(--tan)';
      if(pt.ids && pt.ids.length){
        let x0=1e9, y0=1e9, x1=-1e9, y1=-1e9;
        pt.ids.forEach(id => {
          const b = bmap[id];
          if(!b) return;
          x0 = Math.min(x0, b.x); y0 = Math.min(y0, b.y);
          x1 = Math.max(x1, b.x + b.w); y1 = Math.max(y1, b.y + b.h);
        });
        if(x1 < x0) return;
        const pad = 4;
        const rect = document.createElementNS(ns, 'rect');
        rect.setAttribute('x', x0 - pad); rect.setAttribute('y', y0 - pad);
        rect.setAttribute('width', (x1 - x0) + pad*2); rect.setAttribute('height', (y1 - y0) + pad*2);
        rect.setAttribute('rx', '8'); rect.setAttribute('fill', 'none');
        rect.setAttribute('stroke', col); rect.setAttribute('stroke-width', '2');
        g.appendChild(rect);

        const cx = (x0 + x1)/2;
        const topSide = pt.side !== 'bottom';
        const ly = topSide ? Math.max(16, y0 - 28) : Math.min(stage.clientHeight - 12, y1 + 30);
        const ay = topSide ? y0 - pad - 2 : y1 + pad + 2;
        const path = document.createElementNS(ns, 'path');
        const sy = topSide ? ly + 6 : ly - 10;
        path.setAttribute('d', `M ${cx} ${sy} Q ${cx + 8} ${(sy+ay)/2} ${cx} ${ay}`);
        path.setAttribute('fill', 'none'); path.setAttribute('stroke', col);
        path.setAttribute('stroke-width', '2'); path.setAttribute('marker-end', `url(#arr-${ck})`);
        g.appendChild(path);

        const tx = document.createElementNS(ns, 'text');
        tx.setAttribute('x', clamp((cx / sw)) * (sw - 40) + 20);
        tx.setAttribute('y', ly);
        tx.setAttribute('text-anchor', 'middle');
        tx.setAttribute('fill', col);
        tx.setAttribute('font-size', '12');
        tx.setAttribute('font-weight', '700');
        tx.textContent = pt.label || '';
        g.appendChild(tx);
      } else if(pt.from && pt.to){
        const bf = bmap[pt.from], bt = bmap[pt.to];
        if(!bf || !bt) return;
        const r1 = document.createElementNS(ns, 'rect');
        r1.setAttribute('x', bf.x - 3); r1.setAttribute('y', bf.y - 3);
        r1.setAttribute('width', bf.w + 6); r1.setAttribute('height', bf.h + 6);
        r1.setAttribute('rx', '8'); r1.setAttribute('fill', 'none');
        r1.setAttribute('stroke', col); r1.setAttribute('stroke-width', '2');
        g.appendChild(r1);

        const r2 = document.createElementNS(ns, 'rect');
        r2.setAttribute('x', bt.x - 3); r2.setAttribute('y', bt.y - 3);
        r2.setAttribute('width', bt.w + 6); r2.setAttribute('height', bt.h + 6);
        r2.setAttribute('rx', '8'); r2.setAttribute('fill', 'none');
        r2.setAttribute('stroke', col); r2.setAttribute('stroke-width', '2');
        r2.setAttribute('stroke-dasharray', '4 3');
        g.appendChild(r2);

        const sx = bf.x + bf.w/2, sy = bf.y;
        const ex = bt.x + bt.w/2, ey = bt.y + bt.h + 4;
        const mx = Math.max(sx, ex) + 34;
        const my = (sy + ey)/2;
        const path = document.createElementNS(ns, 'path');
        path.setAttribute('d', `M ${sx} ${sy} Q ${mx} ${my} ${ex} ${ey}`);
        path.setAttribute('fill', 'none'); path.setAttribute('stroke', col);
        path.setAttribute('stroke-width', '2'); path.setAttribute('marker-end', `url(#arr-${ck})`);
        g.appendChild(path);

        if(pt.label){
          const tx = document.createElementNS(ns, 'text');
          tx.setAttribute('x', Math.min(sw - 12, mx + 4));
          tx.setAttribute('y', my);
          tx.setAttribute('text-anchor', 'end');
          tx.setAttribute('fill', col);
          tx.setAttribute('font-size', '12');
          tx.setAttribute('font-weight', '700');
          tx.textContent = pt.label;
          g.appendChild(tx);
        }
      }
    });
    ov.appendChild(g);
  }

  // Synced visual renderers
  const gr = document.getElementById('gr');
  const memView = document.getElementById('memView');
  const ro = document.getElementById('ro');
  const COL = {blue:'var(--ln)', orange:'var(--tan)', green:'var(--ok)', red:'var(--bad)', muted:'var(--muted)'};

  function drawFunctionPlot(svg, cfg, u, params){
    const W = 400, H = 245, padL = 36, padR = 14, padT = 14, padB = 26;
    const [xmin, xmax] = cfg.xRange || [-4, 4];
    const [ymin, ymax] = cfg.yRange || [-5, 5];
    const sx = x => padL + (x - xmin)/(xmax - xmin) * (W - padL - padR);
    const sy = y => H - padB - (y - ymin)/(ymax - ymin) * (H - padT - padB);
    let out = '';

    // Grid
    const xStep = Math.max(0.5, Math.round((xmax - xmin)/6 * 2)/2);
    const yStep = Math.max(0.5, Math.round((ymax - ymin)/5 * 2)/2);
    for(let x = Math.ceil(xmin/xStep)*xStep; x <= xmax + 1e-6; x += xStep){
      const px = sx(x);
      out += `<line x1="${px.toFixed(1)}" y1="${padT}" x2="${px.toFixed(1)}" y2="${H-padB}" stroke="var(--grid)" stroke-width="1"/>`;
      out += `<text x="${px.toFixed(1)}" y="${H-8}" text-anchor="middle" fill="var(--muted)" font-size="11">${Number(x.toFixed(1))}</text>`;
    }
    for(let y = Math.ceil(ymin/yStep)*yStep; y <= ymax + 1e-6; y += yStep){
      const py = sy(y);
      out += `<line x1="${padL}" y1="${py.toFixed(1)}" x2="${W-padR}" y2="${py.toFixed(1)}" stroke="var(--grid)" stroke-width="1"/>`;
      out += `<text x="${padL-6}" y="${(py+4).toFixed(1)}" text-anchor="end" fill="var(--muted)" font-size="11">${Number(y.toFixed(1))}</text>`;
    }
    if(xmin <= 0 && xmax >= 0){
      const px = sx(0);
      out += `<line x1="${px.toFixed(1)}" y1="${padT}" x2="${px.toFixed(1)}" y2="${H-padB}" stroke="var(--line)" stroke-width="1.6"/>`;
    }
    if(ymin <= 0 && ymax >= 0){
      const py = sy(0);
      out += `<line x1="${padL}" y1="${py.toFixed(1)}" x2="${W-padR}" y2="${py.toFixed(1)}" stroke="var(--line)" stroke-width="1.6"/>`;
    }

    // Optional shaded area
    if(cfg.shade){
      const a = cfg.shade.from, b = lerp(a, cfg.shade.to, u);
      const steps = 60;
      let pts = `${sx(a).toFixed(1)},${sy(0).toFixed(1)} `;
      for(let k = 0; k <= steps; k++){
        const xv = lerp(a, b, k/steps);
        const yv = evalExpr(cfg.shade.expr, xv, params);
        if(Number.isFinite(yv)) pts += `${sx(xv).toFixed(1)},${sy(yv).toFixed(1)} `;
      }
      pts += `${sx(b).toFixed(1)},${sy(0).toFixed(1)}`;
      const sc = COL[cfg.shade.color] || 'var(--ln)';
      out += `<polygon points="${pts}" fill="${sc}" fill-opacity="0.18"/>`;
    }

    // Reference lines
    (cfg.hlines || []).forEach(hl => {
      const py = sy(hl.val);
      const col = COL[hl.color] || 'var(--tan)';
      out += `<line x1="${padL}" y1="${py.toFixed(1)}" x2="${W-padR}" y2="${py.toFixed(1)}" stroke="${col}" stroke-width="1.6" stroke-dasharray="5 4"/>`;
      if(hl.label) out += `<text x="${W-padR-4}" y="${(py-5).toFixed(1)}" text-anchor="end" fill="${col}" font-size="11" font-weight="700">${esc(hl.label)}</text>`;
    });
    (cfg.vlines || []).forEach(vl => {
      const px = sx(vl.val);
      const col = COL[vl.color] || 'var(--tan)';
      out += `<line x1="${px.toFixed(1)}" y1="${padT}" x2="${px.toFixed(1)}" y2="${H-padB}" stroke="${col}" stroke-width="1.6" stroke-dasharray="5 4"/>`;
      if(vl.label) out += `<text x="${(px+4).toFixed(1)}" y="${padT+12}" fill="${col}" font-size="11" font-weight="700">${esc(vl.label)}</text>`;
    });

    // Curves
    (cfg.curves || []).forEach(c => {
      let d = '', started = false;
      const N = 160;
      for(let k = 0; k <= N; k++){
        const xv = xmin + (xmax - xmin) * (k / N);
        const yv = evalExpr(c.expr, xv, params);
        if(!Number.isFinite(yv) || yv < ymin - (ymax-ymin) || yv > ymax + (ymax-ymin)){
          started = false; continue;
        }
        const px = sx(xv), py = sy(yv);
        d += (started ? 'L' : 'M') + px.toFixed(1) + ',' + py.toFixed(1) + ' ';
        started = true;
      }
      const col = COL[c.color] || 'var(--ln)';
      out += `<path d="${d}" fill="none" stroke="${col}" stroke-width="2.5" ${c.dashed ? 'stroke-dasharray="6 4"' : ''}/>`;
    });

    // Static markers
    (cfg.markers || []).forEach(m => {
      const px = sx(m.x), py = sy(m.y);
      const col = COL[m.color] || 'var(--ok)';
      out += `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="4.5" fill="${col}" stroke="var(--card)" stroke-width="1.5"/>`;
      if(m.label) out += `<text x="${(px+7).toFixed(1)}" y="${(py-6).toFixed(1)}" fill="${col}" font-size="11" font-weight="700">${esc(m.label)}</text>`;
    });

    // Animated point + tangent
    let liveReadout = cfg.readout || '';
    if(cfg.point){
      const xp = lerp(cfg.point.xFrom, cfg.point.xTo, u);
      const yp = evalExpr(cfg.point.curve, xp, params);
      if(Number.isFinite(yp)){
        const px = sx(xp), py = sy(yp);
        if(cfg.point.showTangent && cfg.point.slopeExpr){
          const sl = evalExpr(cfg.point.slopeExpr, xp, params);
          if(Number.isFinite(sl)){
            const span = (xmax - xmin) * 0.18;
            const x1 = xp - span, y1 = yp - sl * span;
            const x2 = xp + span, y2 = yp + sl * span;
            const tCol = Math.abs(sl) < 0.08 ? 'var(--tan)' : (sl > 0 ? 'var(--ok)' : 'var(--bad)');
            out += `<line x1="${sx(x1).toFixed(1)}" y1="${sy(y1).toFixed(1)}" x2="${sx(x2).toFixed(1)}" y2="${sy(y2).toFixed(1)}" stroke="${tCol}" stroke-width="2.6"/>`;
            liveReadout = `x = ${xp.toFixed(2)}, y = ${yp.toFixed(2)}, slope = ${sl.toFixed(2)}`;
          }
        }
        out += `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="5.5" fill="var(--bar)" stroke="var(--card)" stroke-width="2"/>`;
      }
    }
    svg.innerHTML = out;
    return liveReadout;
  }

  function drawLinearTransform(svg, cfg, u){
    const W = 400, H = 245, cx = W/2, cy = H/2, sc = 36;
    const m0 = cfg.mFrom || [[1,0],[0,1]], m1 = cfg.mTo || [[1,0],[0,1]];
    const a = lerp(m0[0][0], m1[0][0], u), b = lerp(m0[0][1], m1[0][1], u);
    const c = lerp(m0[1][0], m1[1][0], u), d = lerp(m0[1][1], m1[1][1], u);
    const map = (x,y) => [cx + (a*x + b*y)*sc, cy - (c*x + d*y)*sc];
    let out = '';
    for(let k = -4; k <= 4; k++){
      const [x1,y1] = map(k,-4), [x2,y2] = map(k,4);
      const [x3,y3] = map(-4,k), [x4,y4] = map(4,k);
      out += `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="var(--grid)" stroke-width="1.2"/>`;
      out += `<line x1="${x3.toFixed(1)}" y1="${y3.toFixed(1)}" x2="${x4.toFixed(1)}" y2="${y4.toFixed(1)}" stroke="var(--grid)" stroke-width="1.2"/>`;
    }
    const p00 = map(0,0), p10 = map(1,0), p11 = map(1,1), p01 = map(0,1);
    out += `<polygon points="${p00} ${p10} ${p11} ${p01}" fill="var(--ln)" fill-opacity="0.18" stroke="var(--ln)" stroke-width="1.5"/>`;
    out += `<line x1="${p00[0]}" y1="${p00[1]}" x2="${p10[0]}" y2="${p10[1]}" stroke="var(--ok)" stroke-width="3"/>`;
    out += `<line x1="${p00[0]}" y1="${p00[1]}" x2="${p01[0]}" y2="${p01[1]}" stroke="var(--tan)" stroke-width="3"/>`;
    (cfg.vectors || []).forEach(v => {
      const pv = map(v.x, v.y);
      const col = COL[v.color] || 'var(--bar)';
      out += `<line x1="${p00[0]}" y1="${p00[1]}" x2="${pv[0]}" y2="${pv[1]}" stroke="${col}" stroke-width="2.6"/>`;
      out += `<circle cx="${pv[0]}" cy="${pv[1]}" r="4" fill="${col}"/>`;
      if(v.label) out += `<text x="${pv[0]+6}" y="${pv[1]-6}" fill="${col}" font-size="12" font-weight="700">${esc(v.label)}</text>`;
    });
    svg.innerHTML = out;
    const det = a*d - b*c;
    return cfg.readout || `det = ${det.toFixed(2)}`;
  }

  function drawBarLedger(svg, cfg){
    const W = 400, H = 245, items = cfg.items || [];
    const maxV = Math.max(1, ...items.map(it => Math.abs(it.value || 0)));
    const barH = Math.min(34, (H - 40) / Math.max(1, items.length) - 10);
    let out = '';
    items.forEach((it, idx) => {
      const y = 24 + idx * (barH + 14);
      const bw = (Math.abs(it.value || 0) / maxV) * 220;
      const col = COL[it.color] || 'var(--ln)';
      out += `<text x="12" y="${y + barH/2 + 4}" fill="var(--fg)" font-size="12" font-weight="700">${esc(it.label)}</text>`;
      out += `<rect x="132" y="${y}" width="${bw.toFixed(1)}" height="${barH}" rx="6" fill="${col}" fill-opacity="0.82"/>`;
      out += `<text x="${(138 + bw).toFixed(1)}" y="${y + barH/2 + 4}" fill="var(--fg)" font-size="12" font-weight="700">${esc(it.value)} ${esc(it.unit || '')}</text>`;
    });
    svg.innerHTML = out;
    return cfg.readout || '';
  }

  function renderVisual(f, u){
    const v = f.visual;
    const pane = document.getElementById('visualPane');
    if(!v){ pane.style.display = 'none'; return; }
    pane.style.display = '';
    if(v.type === 'memory_trace'){
      gr.style.display = 'none';
      ro.style.display = 'none';
      memView.style.display = 'block';
      const codeHtml = (v.code || []).map((ln, idx) =>
        `<div class="code-ln ${v.activeLine === idx + 1 ? 'act' : ''}"><span class="lnno">${idx+1}</span><span>${v.activeLine === idx + 1 ? '&gt; ' : '  '}${esc(ln)}</span></div>`
      ).join('');
      const varHtml = (v.vars || []).map(vr =>
        `<div class="var-item ${vr.changed ? 'chg' : ''}"><span><b>${esc(vr.name)}</b> <small>(${esc(vr.type || '')})</small></span><span>${esc(vr.value)}</span></div>`
      ).join('') + (v.output && v.output.length ? `<div style="margin-top:8px;color:var(--muted)">stdout: ${esc(v.output.join(' | '))}</div>` : '');
      memView.innerHTML = `<div class="mem-grid"><div class="code-box">${codeHtml}</div><div class="var-box">${varHtml}</div></div>`;
      return;
    }
    gr.style.display = 'block';
    memView.style.display = 'none';
    let txt = '';
    if(v.type === 'function_plot') txt = drawFunctionPlot(gr, v, u, {});
    else if(v.type === 'linear_transform') txt = drawLinearTransform(gr, v, u);
    else if(v.type === 'bar_ledger') txt = drawBarLedger(gr, v);
    else if(v.type === 'diagram_svg'){
      if(v.viewBox) gr.setAttribute('viewBox', v.viewBox);
      gr.innerHTML = v.svg || '';
      txt = v.readout || '';
    }
    if(txt){ ro.style.display = 'block'; ro.textContent = txt; }
    else ro.style.display = 'none';
  }

  // Timeline rendering
  let T = 0, playing = false, speed = 1, lastTs = 0;
  const speeds = [0.5, 0.75, 1, 1.5];
  const sc = document.getElementById('sc');
  sc.max = TOTAL.toFixed(2);
  const pp = document.getElementById('pp');
  const spdBtn = document.getElementById('spd');
  const cnEl = document.getElementById('cn');
  const tmEl = document.getElementById('tm');
  const chipEl = document.getElementById('chip');
  const puzBanner = document.getElementById('puzBanner');
  const puzzles = SPEC.puzzles || [];
  const solvedPuzzles = new Set();

  function fmtTime(s){
    const n = Math.max(0, Math.floor(s));
    return Math.floor(n/60) + ':' + String(n%60).padStart(2,'0');
  }

  function findFrameIdx(t){
    let idx = 0;
    for(let i = 0; i < frames.length; i++){
      if(t >= frames[i].start) idx = i;
    }
    return idx;
  }

  function render(t){
    T = Math.max(0, Math.min(TOTAL, t));
    sc.value = T.toFixed(2);
    tmEl.textContent = fmtTime(T) + ' / ' + fmtTime(TOTAL);
    if(!frames.length) return;
    const idx = findFrameIdx(T);
    const cur = frames[idx];
    const prev = idx > 0 ? frames[idx - 1] : null;
    const rawP = (prev && !reducedMotion) ? clamp((T - cur.start) / TR) : 1;
    const p = ease(rawP);
    const u = clamp((T - cur.start) / Math.max(0.01, cur.dur));

    chipEl.textContent = cur.chip || cur.chName;
    cnEl.textContent = cur.chName;

    // Text crossfade
    sayEls.forEach((el, i) => {
      if(i === idx){
        const op = prev && !reducedMotion ? clamp((rawP - 0.45)/0.55) : 1;
        el.style.opacity = op; el.style.visibility = op > 0.01 ? 'visible' : 'hidden';
      } else if(prev && i === idx - 1 && !reducedMotion){
        const op = clamp(1 - rawP/0.45);
        el.style.opacity = op; el.style.visibility = op > 0.01 ? 'visible' : 'hidden';
      } else {
        el.style.opacity = 0; el.style.visibility = 'hidden';
      }
    });
    noteEls.forEach((el, i) => {
      if(i === idx){
        const op = prev && !reducedMotion ? clamp((rawP - 0.45)/0.55) : 1;
        el.style.opacity = op; el.style.visibility = op > 0.01 ? 'visible' : 'hidden';
      } else if(prev && i === idx - 1 && !reducedMotion){
        const op = clamp(1 - rawP/0.45);
        el.style.opacity = op; el.style.visibility = op > 0.01 ? 'visible' : 'hidden';
      } else {
        el.style.opacity = 0; el.style.visibility = 'hidden';
      }
    });

    // Reset all visible tokens
    visMap.forEach(el => {
      el.style.opacity = '0';
      el.style.pointerEvents = 'none';
      const stk = el.querySelector('.stk');
      if(stk) stk.style.transform = 'scaleX(0) rotate(-7deg)';
    });

    const curBoxes = boxes[idx] || {};
    const prevBoxes = prev ? (boxes[idx - 1] || {}) : {};
    const prevById = {};
    if(prev) prev._tokList.forEach(tk => { prevById[tk.id] = tk; });
    const curById = {};
    cur._tokList.forEach(tk => { curById[tk.id] = tk; });

    // Current frame tokens (slide, crossfade, or fly-in)
    cur._tokList.forEach(tk => {
      const el = visMap.get(tk._key);
      const b1 = curBoxes[tk.id];
      if(!el || !b1) return;
      const ptk = prevById[tk.id];
      const b0 = ptk ? prevBoxes[tk.id] : null;
      if(b0 && ptk._key === tk._key && !reducedMotion){
        const x = lerp(b0.x, b1.x, p), y = lerp(b0.y, b1.y, p);
        el.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`;
        if(tk.bar) el.style.width = lerp(b0.w, b1.w, p).toFixed(1) + 'px';
        el.style.opacity = '1';
      } else if(b0 && !reducedMotion){
        const x = lerp(b0.x, b1.x, p), y = lerp(b0.y, b1.y, p);
        el.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`;
        if(tk.bar) el.style.width = lerp(b0.w, b1.w, p).toFixed(1) + 'px';
        el.style.opacity = clamp((rawP - 0.35)/0.65).toFixed(3);
      } else {
        const fromShelf = (tk.cls || '').includes('c-shelf') && !reducedMotion;
        const dy = fromShelf ? lerp(-42, 0, p) : lerp(10, 0, p);
        el.style.transform = `translate3d(${b1.x.toFixed(1)}px,${(b1.y + dy).toFixed(1)}px,0)`;
        if(tk.bar) el.style.width = b1.w.toFixed(1) + 'px';
        el.style.opacity = reducedMotion ? '1' : clamp((rawP - 0.25)/0.75).toFixed(3);
      }
    });

    // Departing tokens (strike-out then fade, or crossfade out)
    if(prev && !reducedMotion && rawP < 1){
      prev._tokList.forEach(ptk => {
        const b0 = prevBoxes[ptk.id];
        if(!b0) return;
        const ctk = curById[ptk.id];
        if(ctk && ctk._key === ptk._key) return;
        const el = visMap.get(ptk._key);
        if(!el) return;
        if(ctk){
          const b1 = curBoxes[ptk.id] || b0;
          el.style.transform = `translate3d(${lerp(b0.x,b1.x,p).toFixed(1)}px,${lerp(b0.y,b1.y,p).toFixed(1)}px,0)`;
          el.style.opacity = clamp(1 - rawP/0.55).toFixed(3);
        } else {
          el.style.transform = `translate3d(${b0.x.toFixed(1)}px,${b0.y.toFixed(1)}px,0)`;
          if(ptk.bar) el.style.width = b0.w.toFixed(1) + 'px';
          const stk = el.querySelector('.stk');
          if(stk) stk.style.transform = `scaleX(${clamp(rawP/0.45).toFixed(3)}) rotate(-7deg)`;
          el.style.opacity = clamp(1 - Math.max(0, rawP - 0.45)/0.55).toFixed(3);
        }
      });
    }

    // Pointers
    const ptAlpha = (prev && !reducedMotion) ? clamp((rawP - 0.7)/0.3) : 1;
    drawPointers(cur, ptAlpha);

    // Visual
    renderVisual(cur, reducedMotion ? 1 : u);

    // Highlight active chapter button
    document.querySelectorAll('.chaps button').forEach((btn, i) => {
      btn.classList.toggle('on', i === cur.ci);
    });

    // Check if an unsolved puzzle sits right after this chapter
    const pendingPuz = puzzles.findIndex(pz => pz.afterChapter === cur.ci && !solvedPuzzles.has(pz));
    if(pendingPuz >= 0 && u > 0.85){
      puzBanner.classList.add('show');
      document.getElementById('btnOpenPuzzle').onclick = () => activateTab('puzzles');
    } else {
      puzBanner.classList.remove('show');
    }
  }

  function tick(ts){
    if(!playing) return;
    const dt = lastTs ? Math.min(0.1, (ts - lastTs)/1000) : 0;
    lastTs = ts;
    if(T + dt * speed >= TOTAL){
      playing = false;
      pp.textContent = 'Replay';
      render(TOTAL);
      return;
    }
    render(T + dt * speed);
    requestAnimationFrame(tick);
  }

  pp.onclick = () => {
    if(T >= TOTAL - 0.05) T = 0;
    playing = !playing;
    pp.textContent = playing ? 'Pause' : 'Play';
    lastTs = 0;
    if(playing) requestAnimationFrame(tick);
  };
  spdBtn.onclick = () => {
    speed = speeds[(speeds.indexOf(speed) + 1) % speeds.length];
    spdBtn.textContent = speed + 'x';
  };
  sc.oninput = () => {
    playing = false; pp.textContent = 'Play';
    render(parseFloat(sc.value));
  };
  document.getElementById('prevStep').onclick = () => {
    playing = false; pp.textContent = 'Play';
    const i = Math.max(0, findFrameIdx(T) - 1);
    render(frames[i].start + (i > 0 && !reducedMotion ? TR : 0));
  };
  document.getElementById('nextStep').onclick = () => {
    playing = false; pp.textContent = 'Play';
    const i = Math.min(frames.length - 1, findFrameIdx(T) + 1);
    render(frames[i].start + (i > 0 && !reducedMotion ? TR : 0));
  };
  document.addEventListener('keydown', ev => {
    if(ev.target && /INPUT|TEXTAREA|SELECT/.test(ev.target.tagName)) return;
    if(ev.code === 'Space'){ ev.preventDefault(); pp.click(); }
    else if(ev.code === 'ArrowRight'){ ev.preventDefault(); document.getElementById('nextStep').click(); }
    else if(ev.code === 'ArrowLeft'){ ev.preventDefault(); document.getElementById('prevStep').click(); }
  });

  // Chapter ticks
  const ticks = document.getElementById('ticks');
  chapters.forEach(ch => {
    const i = document.createElement('i');
    i.style.left = (ch.start / TOTAL * 100).toFixed(2) + '%';
    ticks.appendChild(i);
  });

  // Build tabbed workbench below player
  const tabsEl = document.getElementById('tabs');
  const panelsEl = document.getElementById('tabPanels');
  const tabDefs = [{id:'chapters', label:'Chapters (' + chapters.length + ')'}];
  if(puzzles.length) tabDefs.push({id:'puzzles', label:'Step Puzzles (' + puzzles.length + ')'});
  if(SPEC.lab) tabDefs.push({id:'lab', label:'Explore Lab'});
  if(SPEC.notebook) tabDefs.push({id:'notebook', label:'Notebook Page'});
  if(SPEC.quiz) tabDefs.push({id:'quiz', label:'Check & Quiz'});

  function activateTab(id){
    tabsEl.querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.tab === id));
    panelsEl.querySelectorAll('.tab-panel').forEach(p => p.classList.toggle('active', p.id === 'panel-' + id));
  }

  tabDefs.forEach((td, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.dataset.tab = td.id;
    b.textContent = td.label;
    b.onclick = () => activateTab(td.id);
    if(i === 0) b.classList.add('on');
    tabsEl.appendChild(b);

    const pnl = document.createElement('div');
    pnl.className = 'tab-panel' + (i === 0 ? ' active' : '');
    pnl.id = 'panel-' + td.id;
    panelsEl.appendChild(pnl);
  });

  // 1. Chapters panel
  const chPanel = document.getElementById('panel-chapters');
  const chGrid = document.createElement('div');
  chGrid.className = 'chaps';
  chapters.forEach((ch, ci) => {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.innerHTML = `<b>${fmtTime(ch.start)}</b><span>${esc(ch.name || ('Chapter ' + (ci + 1)))}</span>`;
    btn.onclick = () => {
      playing = false; pp.textContent = 'Play';
      render(ch.start + (ci > 0 && !reducedMotion ? TR : 0));
    };
    chGrid.appendChild(btn);
  });
  chPanel.appendChild(chGrid);

  // 2. Puzzles panel
  const puzzleLog = [];
  if(puzzles.length){
    const pPanel = document.getElementById('panel-puzzles');
    puzzles.forEach((pz, pi) => {
      const card = document.createElement('div');
      card.className = 'puz-card';
      let attempts = 0;
      card.innerHTML = `
        <div class="badges"><span class="badge warn">Puzzle ${pi+1}</span><span class="badge">After Chapter ${(pz.afterChapter||0)+1}</span></div>
        <div style="font-weight:700;margin-top:4px">${esc(pz.prompt)}</div>
        ${pz.equation ? `<div class="puz-eq">${renderMath(pz.equation)}</div>` : ''}
        <div class="opts"></div>
        <div class="fb"></div>
      `;
      const optsEl = card.querySelector('.opts');
      const fbEl = card.querySelector('.fb');
      (pz.options || []).forEach(opt => {
        const ob = document.createElement('button');
        ob.type = 'button';
        ob.className = 'opt';
        ob.innerHTML = opt.tex ? renderMath(opt.tex) : esc(opt.label || '');
        ob.onclick = () => {
          attempts++;
          optsEl.querySelectorAll('.opt').forEach(x => x.classList.remove('bad','good'));
          if(opt.correct){
            ob.classList.add('good');
            solvedPuzzles.add(pz);
            fbEl.className = 'fb show good';
            fbEl.innerHTML = `<b>Correct!</b> ${esc(opt.feedback || 'Nice work.')} <span style="opacity:.8">(Attempts: ${attempts})</span>`;
            puzzleLog.push(`Puzzle ${pi+1}: solved in ${attempts} attempt(s)`);
            const nextCh = chapters[(pz.afterChapter || 0) + 1];
            if(nextCh){
              const jb = document.createElement('button');
              jb.type = 'button'; jb.className = 'small main'; jb.style.marginTop = '8px';
              jb.textContent = 'Jump to Next Chapter';
              jb.onclick = () => { activateTab('chapters'); render(nextCh.start + (reducedMotion ? 0 : TR)); };
              fbEl.appendChild(document.createElement('br'));
              fbEl.appendChild(jb);
            }
          } else {
            ob.classList.add('bad');
            fbEl.className = 'fb show bad';
            const codeTag = opt.errorCode ? `<span class="badge err" style="margin-right:6px">Error ${esc(opt.errorCode)}</span>` : '';
            fbEl.innerHTML = `${codeTag}<b>Hint (no spoiler):</b> ${esc(opt.hint || 'Check the previous step carefully.')}`;
          }
        };
        optsEl.appendChild(ob);
      });
      pPanel.appendChild(card);
    });
  }

  // 3. Explore Lab panel
  if(SPEC.lab){
    const lab = SPEC.lab;
    const lPanel = document.getElementById('panel-lab');
    lPanel.innerHTML = `
      <h2 style="margin:0 0 4px;font-size:1.05rem">${esc(lab.title || 'Explore Lab')}</h2>
      <p class="sub" style="margin:0 0 12px">${esc(lab.description || '')}</p>
      <div class="lab-grid">
        <div class="card" style="padding:8px;position:relative">
          <svg class="visual-svg" id="labSvg" viewBox="0 0 400 245" role="img" aria-label="Interactive explore lab plot"></svg>
          <div class="ro" id="labRo"></div>
        </div>
        <div>
          <div id="labSliders"></div>
          <div class="cases" id="labCases"></div>
          ${lab.peek ? `<div class="peek-box"><button type="button" class="small" id="btnPeek">Spoiler: Peek Verified Calculation</button><div id="peekVal" style="display:none;margin-top:8px;font-size:.88rem">${esc(lab.peek)}</div></div>` : ''}
        </div>
      </div>
    `;
    const params = {};
    const slWrap = document.getElementById('labSliders');
    const inputs = {};
    (lab.sliders || []).forEach(s => {
      params[s.id] = s.default;
      const row = document.createElement('div');
      row.className = 'slider-row';
      row.innerHTML = `<div class="slider-head"><span>${esc(s.label)}</span><span id="sv-${esc(s.id)}">${s.default}</span></div>
        <input type="range" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.default}" aria-label="${esc(s.label)}">`;
      const inp = row.querySelector('input');
      inp.oninput = () => {
        params[s.id] = parseFloat(inp.value);
        document.getElementById('sv-' + s.id).textContent = params[s.id];
        redrawLab();
      };
      inputs[s.id] = inp;
      slWrap.appendChild(row);
    });
    const casesWrap = document.getElementById('labCases');
    (lab.cases || []).forEach(cs => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'small';
      const icon = cs.badge === 'warn' ? '[!] ' : '[ok] ';
      b.textContent = icon + cs.label;
      b.onclick = () => {
        Object.entries(cs.values || {}).forEach(([k, v]) => {
          params[k] = v;
          if(inputs[k]) inputs[k].value = v;
          const lbl = document.getElementById('sv-' + k);
          if(lbl) lbl.textContent = v;
        });
        redrawLab();
      };
      casesWrap.appendChild(b);
    });
    const btnPeek = document.getElementById('btnPeek');
    if(btnPeek){
      btnPeek.onclick = () => {
        const pv = document.getElementById('peekVal');
        const show = pv.style.display === 'none';
        pv.style.display = show ? 'block' : 'none';
        btnPeek.textContent = show ? 'Hide Spoiler' : 'Spoiler: Peek Verified Calculation';
      };
    }
    function redrawLab(){
      const x0 = params.x0 !== undefined ? params.x0 : 0;
      const cfg = {
        xRange: lab.xRange || [-4, 4],
        yRange: lab.yRange || [-6, 6],
        curves: [{expr: lab.curveExpr, color: 'blue'}],
        point: lab.derivExpr ? {xFrom: x0, xTo: x0, curve: lab.curveExpr, slopeExpr: lab.derivExpr, showTangent: true} : null
      };
      const txt = drawFunctionPlot(document.getElementById('labSvg'), cfg, 1, params);
      document.getElementById('labRo').textContent = txt;
    }
    redrawLab();
  }

  // 4. Notebook Page panel
  if(SPEC.notebook){
    const nb = SPEC.notebook;
    const nPanel = document.getElementById('panel-notebook');
    const linesHtml = (nb.lines || []).map(ln => {
      if(ln.status === 'bad'){
        return `<div class="nb-line bad">
          <div><span class="badge err">Cross out</span> <span class="nb-strike">${renderMath(ln.tex)}</span></div>
          ${ln.reason ? `<div class="nb-why">Why: ${esc(ln.reason)}</div>` : ''}
          ${ln.fix ? `<div class="nb-fix"><b>Write instead:</b> ${renderMath(ln.fix)}</div>` : ''}
        </div>`;
      }
      if(ln.status === 'next'){
        return `<div class="nb-line next">
          <div><span class="badge ok">Write next</span> ${renderMath(ln.tex)}</div>
          ${ln.why ? `<div class="nb-why">Why (do not copy): ${esc(ln.why)}</div>` : ''}
        </div>`;
      }
      return `<div class="nb-line ok">
        <div><span class="badge ok">Correct</span> ${renderMath(ln.tex)}</div>
        ${ln.why ? `<div class="nb-why">Why (do not copy): ${esc(ln.why)}</div>` : ''}
      </div>`;
    }).join('');
    nPanel.innerHTML = `<h2 style="margin:0 0 10px;font-size:1.05rem">${esc(nb.title || 'Notebook Page')}</h2><div class="notebook">${linesHtml}</div>`;
  }

  // 5. Check & Quiz panel
  if(SPEC.quiz){
    const qz = SPEC.quiz;
    const qPanel = document.getElementById('panel-quiz');
    const answers = {};
    let htmlStr = '';
    if(qz.plugBack){
      htmlStr += `<div class="puz-card" style="border-color:var(--ok)"><b>Plug-back check:</b> ${esc(qz.plugBack)}</div>`;
    }
    htmlStr += '<div id="quizList"></div>';
    htmlStr += `<div class="puz-card" id="quizSummary">
      <b>Unaided Quiz Summary</b>
      <div id="quizScore" style="margin-top:4px;color:var(--muted)">Answer the questions above before viewing explanations.</div>
      <div class="conf-row">
        <label for="confRange"><b>Confidence (1-5):</b> <span id="confVal">3</span></label>
        <input type="range" id="confRange" min="1" max="5" step="1" value="3" style="accent-color:var(--ln)">
        <button type="button" class="small main" id="btnCopySummary">Copy Learning Record Summary</button>
        <span class="copy-msg" id="copyMsg"></span>
      </div>
    </div>`;
    qPanel.innerHTML = htmlStr;
    const listEl = document.getElementById('quizList');
    const qs = qz.questions || [];

    function updateScore(){
      const answered = Object.keys(answers).length;
      const right = Object.values(answers).filter(a => a.correct).length;
      const errs = Object.values(answers).filter(a => !a.correct && a.errorCode).map(a => a.errorCode);
      document.getElementById('quizScore').textContent =
        `Answered ${answered}/${qs.length} | Correct on first try: ${right}/${qs.length}` +
        (errs.length ? ` | Error codes: ${errs.join(', ')}` : '');
    }

    qs.forEach((q, qi) => {
      const card = document.createElement('div');
      card.className = 'q-card';
      card.innerHTML = `<div style="font-weight:700;margin-bottom:8px">Q${qi+1}. ${esc(q.prompt)}</div><div class="opts"></div><div class="fb"></div>`;
      const optsEl = card.querySelector('.opts');
      const fbEl = card.querySelector('.fb');
      (q.options || []).forEach(opt => {
        const ob = document.createElement('button');
        ob.type = 'button'; ob.className = 'opt';
        ob.innerHTML = opt.tex ? renderMath(opt.tex) : esc(opt.label || '');
        ob.onclick = () => {
          if(!answers[qi]) answers[qi] = {correct: !!opt.correct, errorCode: opt.errorCode || ''};
          optsEl.querySelectorAll('.opt').forEach(x => x.classList.remove('good','bad'));
          ob.classList.add(opt.correct ? 'good' : 'bad');
          fbEl.className = 'fb show ' + (opt.correct ? 'good' : 'bad');
          const tag = !opt.correct && opt.errorCode ? `<span class="badge err" style="margin-right:6px">Error ${esc(opt.errorCode)}</span>` : '';
          fbEl.innerHTML = `${tag}<b>${opt.correct ? 'Correct:' : 'Not quite:'}</b> ${esc(opt.explain || '')}`;
          updateScore();
        };
        optsEl.appendChild(ob);
      });
      listEl.appendChild(card);
    });

    const confRange = document.getElementById('confRange');
    confRange.oninput = () => { document.getElementById('confVal').textContent = confRange.value; };
    document.getElementById('btnCopySummary').onclick = () => {
      const right = Object.values(answers).filter(a => a.correct).length;
      const errs = Object.values(answers).filter(a => !a.correct && a.errorCode).map(a => a.errorCode);
      const summary = [
        `Lesson: ${SPEC.title} (${SPEC.subject || 'STEM'}, ${mode})`,
        `Unaided quiz first-try accuracy: ${right}/${qs.length}`,
        `Error codes observed: ${errs.length ? errs.join(', ') : 'none'}`,
        `Self-rated confidence: ${confRange.value}/5`,
        `Next step: please log this in learning-record and give me a transfer check if needed.`
      ].join('\n');
      if(navigator.clipboard && navigator.clipboard.writeText){
        navigator.clipboard.writeText(summary).then(() => {
          document.getElementById('copyMsg').textContent = 'Copied to clipboard!';
        }).catch(() => {
          document.getElementById('copyMsg').textContent = summary;
        });
      } else {
        document.getElementById('copyMsg').textContent = summary;
      }
    };
  }

  // Initial measure & render
  function boot(){
    measureAll();
    render(0);
  }
  window.addEventListener('resize', () => { measureAll(); render(T); });
  if(typeof ResizeObserver !== 'undefined'){
    new ResizeObserver(() => { measureAll(); render(T); }).observe(stage);
  }
  boot();
})();
</script>
</body>
</html>
"""


def validate_spec(spec):
    if not isinstance(spec, dict):
        raise ValueError("Top-level JSON must be an object.")
    if not spec.get("title"):
        raise ValueError("Missing required field: 'title'.")
    chapters = spec.get("chapters")
    if not isinstance(chapters, list) or not chapters:
        raise ValueError("Missing required non-empty array: 'chapters'.")
    for ci, ch in enumerate(chapters):
        if not isinstance(ch.get("frames"), list) or not ch["frames"]:
            raise ValueError(f"Chapter {ci} must contain a non-empty 'frames' list.")


def compile_artifact(spec):
    validate_spec(spec)
    title = html.escape(str(spec["title"]))
    # Prevent </script> breakout inside embedded JSON
    safe_json = json.dumps(spec, ensure_ascii=True).replace("</", "<\\/")
    return (
        HTML_TEMPLATE
        .replace("__TITLE__", title)
        .replace("__SPEC_JSON__", safe_json)
    )


def main():
    parser = argparse.ArgumentParser(
        description="Compile a verified JSON lesson spec into a self-contained offline HTML artifact."
    )
    parser.add_argument("spec_json", help="Path to the input JSON spec file.")
    parser.add_argument(
        "-o",
        "--output",
        help="Path to the output .html artifact (defaults to lessons/<stem>.html).",
    )
    args = parser.parse_args()

    with open(args.spec_json, encoding="utf-8") as fh:
        spec = json.load(fh)

    out_html = compile_artifact(spec)
    if args.output:
        out_path = args.output
    else:
        stem = os.path.splitext(os.path.basename(args.spec_json))[0]
        out_path = os.path.join("lessons", f"{stem}.html")

    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out_html)

    print(f"Built offline interactive artifact: {out_path} ({len(out_html):,} bytes)")


if __name__ == "__main__":
    main()
