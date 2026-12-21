# JSON Schema Guide for `scripts/build_artifact.py`

`scripts/build_artifact.py` compiles a verified JSON specification into a single, offline-first, Claude-Artifacts-style `.html` file. Always compute and verify all numerical and symbolic values in Python before writing the JSON.

## CLI usage

```bash
python3 scripts/build_artifact.py lessons/my-lesson.json -o lessons/my-lesson.html
```

To inspect a complete working example, see `skills/learning-coach-core/examples/calculus-ultra-artifact.json`.

## Top-level schema

```json
{
  "title": "Product Rule on x^2 sin(x)",
  "subtitle": "Interactive Ultra artifact built from SymPy-verified values",
  "subject": "Calculus",
  "mode": "ultra",
  "objective": "Differentiate products using (fg)' = f'g + fg' and verify at test points",
  "shelf": [
    {"id": "rule1", "label": "Product rule", "tex": "(fg)' = f'g + fg'"},
    {"id": "rule2", "label": "Power rule", "tex": "\\frac{d}{dx}(x^2) = 2x"},
    {"id": "rule3", "label": "Trig rule", "tex": "\\frac{d}{dx}(\\sin x) = \\cos x"}
  ],
  "chapters": [ ... ],
  "puzzles": [ ... ],
  "lab": { ... },
  "notebook": { ... },
  "quiz": { ... },
  "unaided_prompt": "Now try unaided: differentiate g(x) = x^3 cos(x) and evaluate g'(pi)."
}
```

### Supported `mode` values

- `"widget"`: Interactive video-player stage (moving algebra, pointers, synced visual, timeline scrubber, chapter list, and final unaided prompt).
- `"ultra"`: Everything in `"widget"` plus responsive split-view, interactive step puzzles, live-slider Explore Lab, lined Notebook page, and plug-back check + unaided Quiz.
- `"explainer"`: General interactive visual walkthrough with tabs (Visual Player, Explore Lab, Check Quiz) suitable for any topic beyond STEM.

## 1. `chapters` array (required)

Each chapter contains `name` and `frames`:

```json
{
  "name": "Identify f and g",
  "frames": [
    {
      "chip": "Step 1: Split the product",
      "say": "Treat x^2 and sin(x) as two separate factors multiplied together.",
      "note": "Common trap: do NOT differentiate each factor and multiply the derivatives.",
      "hold": 6.0,
      "row": [
        {"id": "lhs", "tex": "\\frac{d}{dx}["},
        {"id": "f", "tex": "x^2", "cls": "c-ln"},
        {"id": "dot", "tex": "\\cdot"},
        {"id": "g", "tex": "\\sin(x)", "cls": "c-tan"},
        {"id": "rhs", "tex": "]"}
      ],
      "pointers": [
        {"ids": ["f"], "label": "first factor f(x)", "side": "top", "color": "blue"},
        {"ids": ["g"], "label": "second factor g(x)", "side": "bottom", "color": "orange"}
      ],
      "visual": {
        "type": "function_plot",
        "xRange": [-3.5, 3.5],
        "yRange": [-6, 8],
        "curves": [
          {"id": "f", "label": "y = x^2 sin(x)", "expr": "x*x*Math.sin(x)", "color": "blue"}
        ],
        "point": {"xFrom": 0.5, "xTo": 1.5, "curve": "x*x*Math.sin(x)", "slopeExpr": "2*x*Math.sin(x) + x*x*Math.cos(x)", "showTangent": true},
        "readout": "f(x) = x^2 sin(x)"
      }
    }
  ]
}
```

### Token types in `row`

- Standard token: `{"id": "a", "tex": "2x", "cls": ""}`
  - Optional `cls`: `"c-ln"` (blue), `"c-tan"` (orange), `"c-ok"` (green), `"c-bad"` (red), `"c-mut"` (muted), `"c-ans"` (highlighted green final answer badge), `"c-shelf"` (flies in from shelf).
- Fraction token: `{"frac": true, "id": "fr1", "top": [ ...tokens ], "bot": [ ...tokens ]}`
- Line break: `{"br": true}`

### Token animation rules (automatic FLIP)

- Same `id` in consecutive frames -> smoothly glides to the new coordinates.
- Same `id` with changed `tex` -> cross-fades cleanly into the new expression.
- Missing `id` in next frame -> red strike-out bar animates across, then fades out.
- New `id` in next frame -> fades/grows in (or drops down from the rule shelf if `cls` includes `"c-shelf"`).

### Pointer types in `pointers`

- Highlight box + curved arrow: `{"ids": ["f", "g"], "label": "short note", "side": "top" | "bottom", "color": "orange" | "blue" | "green"}`
- Substitution arrow: `{"from": "src_id", "to": "dst_id", "label": "substitute here", "color": "orange" | "blue" | "green"}`

### Built-in synced `visual` types

1. `"function_plot"`:
   - `xRange`: `[xmin, xmax]`, `yRange`: `[ymin, ymax]`
   - `curves`: list of `{"label", "expr", "color", "dashed"}` (JS math expressions in `x`, using `Math.*`)
   - `point`: optional animated point `{"xFrom", "xTo", "curve", "slopeExpr", "showTangent": true}`
   - `shade`: optional shaded integral region `{"expr", "from", "to", "color"}`
   - `hlines` / `vlines`: optional reference lines `[{"val": 0.5, "label": "y = 0.5", "color": "orange"}]`
   - `markers`: optional static dots `[{"x": 1.0, "y": 2.0, "label": "(1, 2)", "color": "green"}]`
   - `readout`: caption displayed cleanly in the corner
2. `"linear_transform"`:
   - `mFrom`: `[[a,b],[c,d]]`, `mTo`: `[[a,b],[c,d]]` (interpolates grid and unit square smoothly)
   - `vectors`: `[{"x": 1, "y": 1, "label": "v1", "color": "green"}]`
   - `readout`: live determinant / eigenvalue readout
3. `"memory_trace"`:
   - `code`: array of code lines
   - `activeLine`: 1-based line number highlighted with an execution arrow
   - `vars`: array of `{"name": "i", "value": "3", "type": "int", "changed": true}`
   - `output`: array of stdout strings
4. `"bar_ledger"`:
   - `items`: array of `{"label": "Bonds broken", "value": 679, "unit": "kJ/mol", "color": "orange"}`
   - `readout`: summary text
5. `"diagram_svg"`:
   - `viewBox`: e.g. `"0 0 400 220"`
   - `svg`: trusted inline SVG markup (shapes, labels, arrows)
   - `readout`: live readout overlay

## 2. `puzzles` array (Ultra mode)

Puzzles sit between chapters (`afterChapter`: 0-based index of the chapter after which the puzzle appears). Wrong choices must never leak the answer and should include an `errorCode` from `assessment-system.md` (for example `C` conceptual, `P` procedural, `S` slip, `M` method choice, `A` assumption).

```json
{
  "afterChapter": 1,
  "prompt": "Using (fg)' = f'g + fg' with f = x^2 and g = sin(x), which expression is correct?",
  "equation": "\\frac{d}{dx}[x^2 \\sin(x)] = ?",
  "options": [
    {"tex": "2x \\cdot \\cos(x)", "correct": false, "errorCode": "C", "hint": "That multiplies f' and g' directly. Check the Product Rule on the shelf: each term keeps one factor unchanged."},
    {"tex": "2x\\sin(x) + x^2\\cos(x)", "correct": true, "feedback": "Correct! Differentiate x^2 while keeping sin(x), then keep x^2 while differentiating sin(x)."},
    {"tex": "2x\\sin(x) - x^2\\cos(x)", "correct": false, "errorCode": "S", "hint": "Check the sign between the two terms in the Product Rule (and the derivative of sin x is +cos x, not -cos x)."}
  ]
}
```

## 3. `lab` object (Ultra / Explainer mode)

Interactive parameter playground with live sliders, real-time SVG plot, preset case chips, and optional spoiler-protected peek:

```json
{
  "title": "Explore Lab: Tangent slope along f(x) = x^2 sin(a x)",
  "description": "Drag x0 and frequency a to see the tangent slope update live from the verified derivative.",
  "xRange": [-3.5, 3.5],
  "yRange": [-10, 10],
  "sliders": [
    {"id": "x0", "label": "Point x0", "min": -3.0, "max": 3.0, "step": 0.1, "default": 1.0},
    {"id": "a", "label": "Frequency a", "min": 0.5, "max": 2.5, "step": 0.1, "default": 1.0}
  ],
  "curveExpr": "x*x*Math.sin(p.a*x)",
  "derivExpr": "2*x*Math.sin(p.a*x) + p.a*x*x*Math.cos(p.a*x)",
  "cases": [
    {"label": "Flat origin (x0 = 0)", "values": {"x0": 0, "a": 1.0}, "badge": "check"},
    {"label": "Rising slope (x0 = 1)", "values": {"x0": 1.0, "a": 1.0}, "badge": "check"},
    {"label": "Falling slope (x0 = 2.5)", "values": {"x0": 2.5, "a": 1.0}, "badge": "warn"}
  ],
  "peek": "At x0 = pi/2 with a = 1: f'(pi/2) = 2(pi/2)(1) + (pi/2)^2(0) = pi approx 3.1416"
}
```

## 4. `notebook` object (Ultra mode)

Ruled notebook page reconstructing what the student wrote (or should copy):

```json
{
  "title": "Write This in Your Notebook",
  "lines": [
    {"status": "ok", "tex": "f(x) = x^2,\\quad g(x) = \\sin(x)", "why": "Name both factors before differentiating."},
    {"status": "bad", "tex": "y' = (2x)(\\cos x)", "reason": "Product rule trap (code C): derivative of a product is not product of derivatives.", "fix": "y' = (2x)\\sin(x) + x^2(\\cos x)"},
    {"status": "next", "tex": "y'(\\pi) = 2\\pi\\sin(\\pi) + \\pi^2\\cos(\\pi) = -\\pi^2", "why": "Plug in a known point to verify."}
  ]
}
```

## 5. `quiz` object (Ultra / Explainer mode)

Plug-back verification check plus 3 to 5 unaided questions with new numbers:

```json
{
  "plugBack": "Check at x = 0: f'(0) = 0 + 0 = 0 (horizontal tangent). Near x = 1: f'(1) = 2 sin(1) + cos(1) approx 2.223.",
  "questions": [
    {
      "prompt": "Find d/dx [x^3 e^(2x)].",
      "options": [
        {"tex": "3x^2 \\cdot 2e^{2x}", "correct": false, "errorCode": "C", "explain": "That multiplies f' and g'. Apply f'g + fg'."},
        {"tex": "e^{2x}(3x^2 + 2x^3)", "correct": true, "explain": "f'g + fg' = 3x^2 e^(2x) + x^3 (2 e^(2x)) = e^(2x)(3x^2 + 2x^3)."},
        {"tex": "e^{2x}(3x^2 + x^3)", "correct": false, "errorCode": "P", "explain": "Missing the inner chain-rule factor of 2 from d/dx(e^(2x))."}
      ]
    }
  ]
}
```
