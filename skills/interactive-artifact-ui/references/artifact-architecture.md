# Offline-First Interactive Artifact Architecture

Use this guide when hand-crafting a custom self-contained HTML artifact (for example, an interactive diagram, physics/circuit simulator, algorithm visualizer, or interactive explainer) or when operating in a web chat agent without shell access.

## 1. Zero-CDN HTML boilerplate

Never rely on external CDNs (`cdn.jsdelivr.net`, `unpkg.com`, `fonts.googleapis.com`) to render core content or layout. Always use system UI and math font stacks, semantic CSS variables, and inline JS/SVG.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Interactive Artifact</title>
<style>
:root {
  --bg: #f4f6fb;
  --surface: #ffffff;
  --surface-alt: #f8f9fc;
  --fg: #182030;
  --muted: #5a657a;
  --border: #d7deeb;
  --accent: #2563eb;
  --accent-soft: rgba(37, 99, 235, 0.12);
  --warm: #d97706;
  --ok: #15803d;
  --bad: #dc2626;
  --font-ui: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-mono: ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #0c1018;
    --surface: #151b28;
    --surface-alt: #1b2232;
    --fg: #eaf0fa;
    --muted: #9aa7bf;
    --border: #2a3347;
    --accent: #60a5fa;
    --accent-soft: rgba(96, 165, 250, 0.16);
    --warm: #fbbf24;
    --ok: #4ade80;
    --bad: #f87171;
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #0c1018;
  --surface: #151b28;
  --surface-alt: #1b2232;
  --fg: #eaf0fa;
  --muted: #9aa7bf;
  --border: #2a3347;
  --accent: #60a5fa;
  --accent-soft: rgba(96, 165, 250, 0.16);
  --warm: #fbbf24;
  --ok: #4ade80;
  --bad: #f87171;
  color-scheme: dark;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--fg);
  font-family: var(--font-ui);
  line-height: 1.5;
}
</style>
</head>
<body>
  <!-- Self-contained interactive UI goes here -->
</body>
</html>
```

## 2. Theme sync with Artifact Studio

When an artifact is previewed inside `scripts/artifact_studio.py`, the workbench can broadcast theme changes via `window.postMessage({ type: "artifact-theme", theme: "light" | "dark" | "auto" }, "*")`. Listen for it so the workbench toggle works seamlessly:

```js
window.addEventListener("message", (ev) => {
  if (!ev.data || ev.data.type !== "artifact-theme") return;
  const root = document.documentElement;
  if (ev.data.theme === "light" || ev.data.theme === "dark") {
    root.setAttribute("data-theme", ev.data.theme);
  } else {
    root.removeAttribute("data-theme");
  }
});
```

## 3. Claude-Artifacts-grade design standards

- **Single source of state:** Keep interactive state in one plain object (or single timeline variable `t`) and drive the DOM/SVG from a pure `render(state)` function so scrubbing, sliders, resets, and theme switches never desync.
- **Clarity over clutter:** Use a clean top header (title + mode/topic chip + theme toggle), one focused primary canvas/stage, and compact tabbed or split panels for secondary tools (Explore Lab, Notebook, Quiz).
- **Accessible visuals:**
  - Minimum `12px` text inside SVGs and charts.
  - Use `viewBox` on all `<svg>` elements so graphics scale crisply from `390px` phone screens to desktop monitors without clipping.
  - Pair colors with icons, line styles (solid vs dashed), or text badges so colorblind users get the full signal.
- **Tap targets and keyboard controls:** Buttons and controls should be at least `40px` to `44px` tall on touch screens. Support `Space` for play/pause and arrow keys for stepping.
- **Reduced motion:** Check `window.matchMedia("(prefers-reduced-motion: reduce)").matches` and disable continuous transitions when enabled, providing explicit Previous / Next buttons.

## 4. Antigravity-specific HTML Artifact notes

When running inside Antigravity and delivering an artifact natively via Antigravity's HTML Artifact pane:
- Follow the active workspace's `generative_ui` conventions for inline embeds (`<= 450px` tall, single control row, flush background) versus standalone side-pane artifacts (full Widget / Ultra split-view apps).
- Never reference external CDN scripts other than host-allowlisted assets. Self-contained inline CSS/JS/SVG works in both Antigravity and the standalone `artifact_studio.py` browser workbench.
