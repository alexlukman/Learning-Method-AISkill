# Marking Up a Photo of the Student's Work

Use this when a student sends a photo of handwritten work (book, worksheet, whiteboard) and wants it checked, or when they seem stuck and the mistake is probably on one specific line. It works in every mode and every subject.

The mark colors, the rules about never inventing mistakes, and the helper script come from **Teach Me Anything** by Kenzie (GitHub @MyBoyAKS). The script `../scripts/annotate_photo.py` is MIT licensed and copied unchanged except for a header comment. This file adapts the method to the rules of this repository. See the README for credit.

## When to ask for a photo

If the student says "I don't get it", gives an answer that does not match, or asks the same thing twice, ask for a photo of what they wrote. The error is usually on one line, and seeing it beats guessing.

## The marks

| Mark | Means | Always add |
|---|---|---|
| Red circle or box around the smallest wrong thing (one sign, one number, one line) | wrong | a short reason |
| Green text beside each red mark, joined by a line | the correction | exactly what to write instead |
| Yellow box | not wrong, but could be better: a missing justification, a shorter way, clearer notation | the option |
| Green tick next to a line | correct (use on the key results) | nothing |

## Rules

1. **Check every line**, not only the final answer.
2. **Verify before marking red.** Recompute the step in code or by an independent method. A wrong red mark is worse than no mark. If you are not sure a line is wrong, mark it yellow and say you are unsure.
3. **Every red mark gets a reason**, and a green fix unless the student asked for hints only.
4. **If everything is correct, use no red at all.** Say so, use ticks and yellow only. Never invent mistakes.
5. **Never invent lines** the student did not write. If handwriting is unreadable, ask what it says instead of guessing.
6. **Number the marks** (red 1, yellow 1, and so on) and list them in the reply too.
7. **Hints only:** if the student says "hint only" or "don't give me the answer", draw the red marks with reasons and **no** green corrections. Point to the rule they need, not the result.
8. **Graded exam or quiz in progress:** do not mark or solve it. Offer concept help that does not answer the graded item (core SKILL.md).
9. **Classify each red mark** with the error codes in `assessment-system.md` and log repeated ones in the learning record.
10. **Yellow is advice, never a penalty.**
11. **Privacy:** work only with the photo the student gave. Do not save it into the repository. Write marked images to a git-ignored folder such as `lessons/`.
12. After marking, **ask the student to redo the corrected line on their own**, then give a twin problem if a full solution was revealed (core rule 7).

## How to draw (use the first that works)

1. **You can run Python:** draw on the student's own photo with `../scripts/annotate_photo.py` (needs Pillow). Send the marked image back.
2. **You can make web pages but not run code:** show the photo in a page with an SVG overlay of the same marks, or rebuild their work as a notebook-style page with the same colors.
3. **Chat only:** quote each line and use red, green, yellow and tick labels in text.

## Using the script

```bash
python3 skills/learning-coach-core/scripts/annotate_photo.py photo.jpg marks.json lessons/marked.png
```
(If the skills were installed into an agent-specific folder such as `.agents/skills/`, `.claude/skills/`, or `~/.codex/skills/`, run `annotate_photo.py` from that installed skill directory.)

Positions are fractions (0 to 1) of the photo width and height, so estimate them by looking at the photo. Example `marks.json`:

```json
[
  {"color": "red", "shape": "circle", "box": [0.36, 0.62, 0.47, 0.68], "label": "1", "note": "sign: (-) divided by (-) is +"},
  {"color": "green", "text": "b = 9/2", "near": 0, "side": "right"},
  {"color": "yellow", "shape": "box", "box": [0.10, 0.40, 0.40, 0.46], "label": "1",
   "note": "fine, or write -2a = 3 directly", "note_at": [0.50, 0.38]},
  {"color": "green", "shape": "check", "at": [0.75, 0.82]}
]
```

- `shape` is `box` or `circle`. `near` is the index of the red mark a green fix belongs to. `side` is `right`, `left`, `below` or `above`.
- Notes go below the mark by default. Use `"note_side": "right"` or `"note_at": [x, y]` to put them in empty space so they do not cover the student's writing.
- **Always look at the result before sending.** Every mark must sit on the right line and no note may hide writing. Adjust the fractions and run again until it is right. A tick can land on top of writing if its position is off (this happened in a test of the script on a synthetic image).

The script was run in this repository on a synthetic image only, never on a real photo of handwriting. Treat photo placement as unverified until you have looked at the output.

## Reply template

```
Here is your page marked up (red = wrong, green = fix, yellow = could be better, tick = correct).

Red 1, line ...: ...  ->  green: write ...
Yellow 1, line ...: fine, but ...  (option: ...)

Everything else is correct.
Your turn: redo line ... on your own.
Check: your answer should be ...
```
