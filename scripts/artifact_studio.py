#!/usr/bin/env python3
"""Local Claude-Artifacts-style live workbench server for ANY AI agent.

Usage:
    python3 scripts/artifact_studio.py --dir lessons --port 4173 --open

Gives terminal and IDE agents (Codex, Gemini CLI, Claude Code, Cursor, Windsurf,
Cline, OpenCode, Copilot, Aider) a live Claude-Artifacts-style browser UI:
  - Auto-detects new or edited .html artifacts in lessons/ (live reload)
  - Preview / Split / Source Code views with Copy and Download buttons
  - Desktop / Tablet (768 px) / Phone (390 px) responsive viewport frame
  - Light / Dark / Auto theme switcher synced into the artifact iframe
  - Built-in showcase demos from skills/learning-coach-core/examples/
  - Zero external dependencies (Python 3 stdlib only, works 100% offline)
"""
import argparse
import html
import json
import os
import re
import sys
import threading
import time
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_EXAMPLES = REPO_ROOT / "skills" / "learning-coach-core" / "examples"


STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Learning Method - Artifact Studio</title>
<style>
:root{
  --bg:#0e1117;
  --sidebar:#131823;
  --bar:#161c28;
  --surface:#1c2333;
  --fg:#e9effa;
  --muted:#95a3bc;
  --border:#2a3449;
  --accent:#60a5fa;
  --ok:#4ade80;
  --bar-accent:#ff5c7a;
  --canvas:#090c12;
  --ui:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  --mono:ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace;
  color-scheme:dark;
}
:root[data-studio-theme="light"]{
  --bg:#f1f4fa;
  --sidebar:#ffffff;
  --bar:#ffffff;
  --surface:#f5f7fc;
  --fg:#182030;
  --muted:#5a657a;
  --border:#d5dce9;
  --accent:#2563eb;
  --ok:#15803d;
  --bar-accent:#d0263f;
  --canvas:#e6eaf3;
  color-scheme:light;
}
*{box-sizing:border-box}
html,body{height:100%;margin:0;background:var(--bg);color:var(--fg);font-family:var(--ui);overflow:hidden}
.shell{display:flex;height:100vh;width:100vw}
.sidebar{
  width:280px;
  min-width:240px;
  background:var(--sidebar);
  border-right:1px solid var(--border);
  display:flex;
  flex-direction:column;
  transition:width .18s ease,min-width .18s ease;
}
.sidebar.hidden{width:0;min-width:0;overflow:hidden;border-right:none}
.sb-head{padding:14px 14px 10px;border-bottom:1px solid var(--border)}
.brand{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px}
.brand h1{font-size:.98rem;margin:0;letter-spacing:-.01em}
.live-pill{
  display:inline-flex;align-items:center;gap:6px;font-size:.7rem;font-weight:700;
  padding:2px 8px;border-radius:999px;border:1px solid var(--border);color:var(--ok);
  background:color-mix(in srgb,var(--ok) 10%,transparent);
}
.dot{width:7px;height:7px;border-radius:50%;background:var(--ok);display:inline-block}
.search{
  width:100%;padding:7px 10px;border-radius:9px;border:1px solid var(--border);
  background:var(--surface);color:var(--fg);font:inherit;font-size:.84rem;
}
.sb-list{flex:1;overflow-y:auto;padding:10px}
.grp-label{
  font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;
  color:var(--muted);margin:10px 6px 6px;
}
.item{
  width:100%;text-align:left;background:transparent;border:1px solid transparent;
  color:var(--fg);padding:8px 10px;border-radius:10px;cursor:pointer;display:block;
  margin-bottom:4px;font:inherit;
}
.item:hover{background:var(--surface);border-color:var(--border)}
.item.active{
  background:color-mix(in srgb,var(--accent) 14%,var(--surface));
  border-color:var(--accent);
}
.item-title{font-weight:600;font-size:.86rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.item-meta{font-size:.73rem;color:var(--muted);margin-top:2px;display:flex;justify-content:space-between;gap:6px}
.sb-foot{padding:10px 14px;border-top:1px solid var(--border);font-size:.75rem;color:var(--muted)}

.main{flex:1;display:flex;flex-direction:column;min-width:0;height:100vh}
.toolbar{
  display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:8px 12px;
  background:var(--bar);border-bottom:1px solid var(--border);
}
.tb-title{
  font-weight:700;font-size:.9rem;white-space:nowrap;overflow:hidden;
  text-overflow:ellipsis;max-width:260px;margin-right:auto;
}
.seg{
  display:inline-flex;border:1px solid var(--border);border-radius:9px;
  overflow:hidden;background:var(--surface);
}
.seg button{
  border:none;border-radius:0;background:transparent;color:var(--muted);
  padding:6px 10px;font:inherit;font-size:.78rem;font-weight:600;cursor:pointer;
}
.seg button.on{background:var(--accent);color:#fff}
.btn{
  border:1px solid var(--border);background:var(--surface);color:var(--fg);
  border-radius:9px;padding:6px 10px;font:inherit;font-size:.78rem;font-weight:600;
  cursor:pointer;
}
.btn:hover{border-color:var(--accent)}

.workspace{flex:1;display:flex;min-height:0;background:var(--canvas);position:relative}
.pane-preview{
  flex:1;display:flex;align-items:center;justify-content:center;
  overflow:auto;padding:12px;min-width:0;
}
.frame-shell{
  width:100%;height:100%;background:#fff;border-radius:12px;overflow:hidden;
  border:1px solid var(--border);box-shadow:0 8px 30px rgba(0,0,0,.22);
  transition:width .2s ease;display:flex;flex-direction:column;
}
.frame-shell.vp-tablet{width:768px;max-width:100%}
.frame-shell.vp-phone{width:390px;max-width:100%;border-radius:26px;border:4px solid var(--border)}
iframe{width:100%;height:100%;border:none;background:transparent}
.pane-code{
  width:46%;min-width:300px;border-left:1px solid var(--border);background:var(--sidebar);
  display:none;flex-direction:column;min-height:0;
}
.pane-code.full{width:100%;border-left:none}
.code-pre{
  flex:1;margin:0;padding:14px;overflow:auto;font-family:var(--mono);
  font-size:.78rem;line-height:1.5;white-space:pre;color:var(--fg);
}
.empty{
  text-align:center;max-width:460px;padding:24px;color:var(--muted);
}
.empty code{background:var(--surface);padding:2px 6px;border-radius:6px;color:var(--fg)}
.toast{
  position:fixed;right:16px;bottom:16px;background:var(--bar);border:1px solid var(--accent);
  color:var(--fg);padding:8px 14px;border-radius:10px;font-size:.82rem;font-weight:600;
  opacity:0;pointer-events:none;transition:opacity .2s;z-index:99;
}
.toast.show{opacity:1}
</style>
</head>
<body>
<div class="shell">
  <aside class="sidebar" id="sidebar">
    <div class="sb-head">
      <div class="brand">
        <h1>Artifact Studio</h1>
        <span class="live-pill"><span class="dot"></span>Live Watch</span>
      </div>
      <input type="search" class="search" id="search" placeholder="Filter artifacts..." aria-label="Filter artifacts">
    </div>
    <div class="sb-list" id="sbList"></div>
    <div class="sb-foot" id="sbFoot">Watching lessons/ for agent artifacts</div>
  </aside>

  <main class="main">
    <div class="toolbar">
      <button type="button" class="btn" id="btnSidebar" title="Toggle sidebar">Menu</button>
      <div class="tb-title" id="tbTitle">Select an artifact</div>

      <div class="seg" role="group" aria-label="View mode">
        <button type="button" data-view="preview" class="on">Preview</button>
        <button type="button" data-view="split">Split</button>
        <button type="button" data-view="code">Code</button>
      </div>

      <div class="seg" role="group" aria-label="Viewport width">
        <button type="button" data-vp="desktop" class="on">Desktop</button>
        <button type="button" data-vp="tablet">768px</button>
        <button type="button" data-vp="phone">390px</button>
      </div>

      <button type="button" class="btn" id="btnTheme">Theme: Dark</button>
      <button type="button" class="btn" id="btnCopy">Copy HTML</button>
      <button type="button" class="btn" id="btnDownload">Download</button>
      <button type="button" class="btn" id="btnOpenTab">Open Tab</button>
    </div>

    <div class="workspace">
      <div class="pane-preview" id="panePreview">
        <div class="frame-shell" id="frameShell">
          <iframe id="previewFrame" title="Artifact Preview"></iframe>
        </div>
        <div class="empty" id="emptyState" style="display:none">
          <h2>No artifacts yet</h2>
          <p>Ask any AI agent (Codex, Gemini CLI, Cursor, Windsurf, Antigravity, Claude Code) to build a Widget or Ultra lesson, or run:<br>
          <code>python3 scripts/build_artifact.py spec.json</code></p>
        </div>
      </div>
      <div class="pane-code" id="paneCode">
        <pre class="code-pre" id="codePre"></pre>
      </div>
    </div>
  </main>
</div>
<div class="toast" id="toast"></div>

<script>
(function(){
  let artifacts = [];
  let activeKey = null;
  let activeSource = '';
  let lastVersion = '';
  let knownLessonKeys = new Set();
  let viewMode = 'preview';
  let viewport = 'desktop';
  let theme = 'dark';

  const sbList = document.getElementById('sbList');
  const search = document.getElementById('search');
  const tbTitle = document.getElementById('tbTitle');
  const frameShell = document.getElementById('frameShell');
  const previewFrame = document.getElementById('previewFrame');
  const panePreview = document.getElementById('panePreview');
  const paneCode = document.getElementById('paneCode');
  const codePre = document.getElementById('codePre');
  const emptyState = document.getElementById('emptyState');
  const toastEl = document.getElementById('toast');

  function toast(msg){
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    setTimeout(() => toastEl.classList.remove('show'), 2000);
  }

  function applyLayout(){
    panePreview.style.display = viewMode === 'code' ? 'none' : 'flex';
    paneCode.style.display = viewMode === 'preview' ? 'none' : 'flex';
    paneCode.classList.toggle('full', viewMode === 'code');
    frameShell.className = 'frame-shell' + (viewport === 'tablet' ? ' vp-tablet' : viewport === 'phone' ? ' vp-phone' : '');
  }

  function syncIframeTheme(){
    try{
      if(previewFrame.contentWindow){
        previewFrame.contentWindow.postMessage({type:'artifact-theme', theme}, '*');
      }
    }catch(_e){}
  }

  previewFrame.addEventListener('load', syncIframeTheme);

  function applyTheme(t){
    theme = t;
    document.documentElement.setAttribute('data-studio-theme', t === 'light' ? 'light' : 'dark');
    document.getElementById('btnTheme').textContent = 'Theme: ' + (t === 'light' ? 'Light' : 'Dark');
    syncIframeTheme();
  }
  applyTheme('dark');

  function fmtSize(b){
    return b < 1024 ? b + ' B' : (b/1024).toFixed(1) + ' KB';
  }

  function renderSidebar(){
    const q = (search.value || '').trim().toLowerCase();
    const groups = {lessons: [], examples: []};
    artifacts.forEach(a => {
      if(q && !(a.title.toLowerCase().includes(q) || a.name.toLowerCase().includes(q))) return;
      (groups[a.group] || groups.lessons).push(a);
    });
    let html = '';
    const renderGroup = (label, list) => {
      if(!list.length) return;
      html += `<div class="grp-label">${label} (${list.length})</div>`;
      list.forEach(a => {
        const key = a.group + '/' + a.name;
        const on = key === activeKey ? ' active' : '';
        html += `<button type="button" class="item${on}" data-key="${encodeURIComponent(key)}">
          <div class="item-title">${a.title.replace(/</g,'&lt;')}</div>
          <div class="item-meta"><span>${a.name.replace(/</g,'&lt;')}</span><span>${fmtSize(a.size)}</span></div>
        </button>`;
      });
    };
    renderGroup('Generated Lessons', groups.lessons);
    renderGroup('Built-in Demos', groups.examples);
    if(!html) html = '<div style="padding:12px;color:var(--muted);font-size:.84rem">No matching artifacts.</div>';
    sbList.innerHTML = html;
    sbList.querySelectorAll('.item').forEach(btn => {
      btn.onclick = () => selectArtifact(decodeURIComponent(btn.dataset.key), true);
    });
  }

  async function selectArtifact(key, forceReload){
    const item = artifacts.find(a => (a.group + '/' + a.name) === key);
    if(!item){
      frameShell.style.display = 'none';
      emptyState.style.display = 'block';
      return;
    }
    frameShell.style.display = 'flex';
    emptyState.style.display = 'none';
    activeKey = key;
    tbTitle.textContent = item.title + ' (' + item.name + ')';
    renderSidebar();
    const url = `/api/artifact/${encodeURIComponent(item.group)}/${encodeURIComponent(item.name)}?v=${item.mtime}`;
    if(forceReload || previewFrame.dataset.src !== url){
      previewFrame.dataset.src = url;
      previewFrame.src = url;
    }
    try{
      const r = await fetch(`/api/source/${encodeURIComponent(item.group)}/${encodeURIComponent(item.name)}?v=${item.mtime}`);
      activeSource = await r.text();
      codePre.textContent = activeSource;
    }catch(_e){}
  }

  async function poll(){
    try{
      const r = await fetch('/api/artifacts');
      const data = await r.json();
      if(data.version === lastVersion) return;
      const firstLoad = !lastVersion;
      lastVersion = data.version;
      artifacts = data.items || [];
      document.getElementById('sbFoot').textContent = `Watching ${data.lessons_dir} (${artifacts.length} artifacts)`;

      // Auto-focus newly created artifact in lessons/
      const lessonItems = artifacts.filter(a => a.group === 'lessons');
      let newestNew = null;
      if(!firstLoad){
        lessonItems.forEach(a => {
          const k = a.group + '/' + a.name;
          if(!knownLessonKeys.has(k)) newestNew = k;
        });
      }
      knownLessonKeys = new Set(lessonItems.map(a => a.group + '/' + a.name));

      renderSidebar();
      if(newestNew){
        toast('New artifact detected: ' + newestNew.split('/')[1]);
        selectArtifact(newestNew, true);
      } else if(!activeKey){
        const preferred = artifacts.find(a => a.group === 'lessons')
          || artifacts.find(a => a.name === 'calculus-ultra-artifact.html')
          || artifacts[0];
        if(preferred) selectArtifact(preferred.group + '/' + preferred.name, true);
        else selectArtifact(null, false);
      } else {
        selectArtifact(activeKey, true);
      }
    }catch(_e){}
  }

  // Controls
  document.getElementById('btnSidebar').onclick = () => document.getElementById('sidebar').classList.toggle('hidden');
  search.oninput = renderSidebar;
  document.querySelectorAll('[data-view]').forEach(b => {
    b.onclick = () => {
      viewMode = b.dataset.view;
      document.querySelectorAll('[data-view]').forEach(x => x.classList.toggle('on', x === b));
      applyLayout();
    };
  });
  document.querySelectorAll('[data-vp]').forEach(b => {
    b.onclick = () => {
      viewport = b.dataset.vp;
      document.querySelectorAll('[data-vp]').forEach(x => x.classList.toggle('on', x === b));
      applyLayout();
    };
  });
  document.getElementById('btnTheme').onclick = () => applyTheme(theme === 'dark' ? 'light' : 'dark');
  document.getElementById('btnCopy').onclick = () => {
    if(!activeSource) return;
    navigator.clipboard.writeText(activeSource).then(() => toast('Copied HTML source')).catch(() => toast('Copy unavailable'));
  };
  document.getElementById('btnDownload').onclick = () => {
    if(!activeKey || !activeSource) return;
    const blob = new Blob([activeSource], {type:'text/html'});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = activeKey.split('/')[1];
    a.click();
    URL.revokeObjectURL(a.href);
  };
  document.getElementById('btnOpenTab').onclick = () => {
    if(!activeKey) return;
    const [grp, name] = activeKey.split('/');
    window.open(`/api/artifact/${encodeURIComponent(grp)}/${encodeURIComponent(name)}`, '_blank');
  };

  applyLayout();
  poll();
  setInterval(poll, 1200);
})();
</script>
</body>
</html>
"""


def extract_title(path: Path) -> str:
    try:
        head = path.read_text(encoding="utf-8", errors="replace")[:4096]
        m = re.search(r"<title>(.*?)</title>", head, re.I | re.S)
        if m:
            return html.unescape(m.group(1).strip())
    except OSError:
        pass
    return path.stem


def scan_artifacts(lessons_dir: Path, examples_dir: Path):
    items = []
    for group, root in (("lessons", lessons_dir), ("examples", examples_dir)):
        if not root or not root.is_dir():
            continue
        for fn in sorted(root.iterdir(), key=lambda p: p.stat().st_mtime if p.is_file() else 0, reverse=True):
            if fn.is_file() and fn.suffix.lower() == ".html":
                st = fn.stat()
                items.append({
                    "group": group,
                    "name": fn.name,
                    "title": extract_title(fn),
                    "size": st.st_size,
                    "mtime": int(st.st_mtime * 1000),
                })
    version = "|".join(f"{it['group']}/{it['name']}:{it['mtime']}:{it['size']}" for it in items)
    return {"version": version, "lessons_dir": str(lessons_dir), "items": items}


def make_handler(lessons_dir: Path, examples_dir: Path):
    roots = {"lessons": lessons_dir.resolve(), "examples": examples_dir.resolve()}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            return

        def send_bytes(self, code, content_type, data: bytes):
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def resolve_artifact(self, group: str, name: str):
            base = roots.get(group)
            if not base:
                return None
            safe_name = os.path.basename(urllib.parse.unquote(name))
            if not safe_name.lower().endswith(".html"):
                return None
            target = (base / safe_name).resolve()
            if target.parent != base or not target.is_file():
                return None
            return target

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            path = parsed.path
            if path in ("/", "/index.html"):
                self.send_bytes(200, "text/html; charset=utf-8", STUDIO_HTML.encode("utf-8"))
                return
            if path == "/api/artifacts":
                payload = json.dumps(scan_artifacts(lessons_dir, examples_dir)).encode("utf-8")
                self.send_bytes(200, "application/json; charset=utf-8", payload)
                return
            m = re.fullmatch(r"/api/(artifact|source)/(lessons|examples)/([^/]+)", path)
            if m:
                kind, group, name = m.groups()
                target = self.resolve_artifact(group, name)
                if not target:
                    self.send_bytes(404, "text/plain; charset=utf-8", b"Artifact not found")
                    return
                ctype = "text/html; charset=utf-8" if kind == "artifact" else "text/plain; charset=utf-8"
                self.send_bytes(200, ctype, target.read_bytes())
                return
            self.send_bytes(404, "text/plain; charset=utf-8", b"Not found")

    return Handler


def run_self_check(lessons_dir: Path, examples_dir: Path) -> int:
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(lessons_dir, examples_dir))
    port = server.server_address[1]
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    try:
        base = f"http://127.0.0.1:{port}"
        with urllib.request.urlopen(base + "/") as r:
            assert r.status == 200 and b"Artifact Studio" in r.read()
        with urllib.request.urlopen(base + "/api/artifacts") as r:
            data = json.loads(r.read().decode("utf-8"))
            assert any(it["name"] == "calculus-ultra-artifact.html" for it in data["items"])
        with urllib.request.urlopen(base + "/api/artifact/examples/calculus-ultra-artifact.html") as r:
            body = r.read()
            assert r.status == 200 and b"Product Rule" in body
        print(f"Artifact Studio self-check passed ({len(data['items'])} artifacts discovered).")
        return 0
    finally:
        server.shutdown()
        server.server_close()


def main():
    parser = argparse.ArgumentParser(description="Run local Claude-Artifacts-style workbench server.")
    parser.add_argument("--dir", default="lessons", help="Directory to watch for generated .html artifacts.")
    parser.add_argument("--examples-dir", default=str(DEFAULT_EXAMPLES), help="Directory of built-in example artifacts.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default 127.0.0.1).")
    parser.add_argument("--port", type=int, default=4173, help="Port to listen on (default 4173).")
    parser.add_argument("--open", action="store_true", help="Open the workbench in the default browser.")
    parser.add_argument("--check", action="store_true", help="Run a headless smoke test and exit.")
    args = parser.parse_args()

    lessons_dir = Path(args.dir)
    lessons_dir.mkdir(parents=True, exist_ok=True)
    examples_dir = Path(args.examples_dir)

    if args.check:
        sys.exit(run_self_check(lessons_dir, examples_dir))

    server = ThreadingHTTPServer((args.host, args.port), make_handler(lessons_dir, examples_dir))
    url = f"http://{args.host}:{args.port}/"
    print(f"Artifact Studio running at {url}")
    print(f"Watching generated artifacts in: {lessons_dir.resolve()}")
    print("Press Ctrl+C to stop.")
    if args.open:
        threading.Timer(0.4, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped Artifact Studio.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
