# Example pages: notice

These three pages and `../scripts/annotate_photo.py` come from **Teach Me Anything** by Kenzie (GitHub @MyBoyAKS), https://github.com/MyBoyAKS/Teach-Me-Anything. The example code is under the MIT License (`LICENSE-CODE-MIT.txt`). They are copied unchanged. Their topics are demos about an unrelated learner, so do not infer anything about the current student from them.

| File | What it shows |
|---|---|
| `calculus-ultra-artifact.json` & `.html` | Offline-first, zero-CDN Ultra Artifact built by `scripts/build_artifact.py`: Product Rule on `x^2 sin(x)` with FLIP equation morph, pointers, synced tangent plot, step puzzle, live Explore Lab, lined Notebook, and unaided Quiz. |
| `widget-demo-basic.html` | Solving 2x + 3 = 7. Terms slide and morph while two lines on a graph move. |
| `widget-demo-pointers.html` | A calculus homework step with highlight boxes and arrows, including a curved substitution arrow. |
| `ultra-puzzle-demo.html` | A "pick the next step" puzzle: a wrong pick gives a hint, the right pick continues. |

The three original Teach Me Anything files load MathJax and a font from public CDNs, so they need a network connection. By contrast, `calculus-ultra-artifact.html` (and every artifact compiled by `scripts/build_artifact.py`) is 100% offline-first and zero-CDN, rendering math and visuals cleanly inside strict CSP artifact panes or local `scripts/artifact_studio.py`.

## Test status in this repository

`widget-demo-pointers.html` and `ultra-puzzle-demo.html` were opened in Chrome at 390 pixels wide in light and dark mode. The page width fit the phone (no horizontal scroll) and the dark theme applied. The maths content did **not** render, because the workspace could not reach the public CDN that loads MathJax, and the player showed 0:00 / 0:00. So the content, animation and puzzles were **not** tested here. Test on a machine with internet access.
