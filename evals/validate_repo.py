#!/usr/bin/env python3
"""Static checks for the skill repository.

Run from the repository root:  python3 evals/validate_repo.py

Checks (these are structural checks only, they do not test teaching quality):
  1. Every .claude/skills/<dir>/SKILL.md has YAML frontmatter with name and description.
  2. name equals the folder name, uses lowercase letters, digits and hyphens, at most 64 chars.
  3. description is non-empty and at most 1024 characters, with no angle brackets.
  4. SKILL.md is at most 500 lines.
  5. Every `references/...` and `../<skill>/references/...` file mentioned in a SKILL.md exists.
  5b. Every subject skill points to the shared learning-modes reference.
  6. Every subject skill refers to learning-coach-core.
  7. No em dashes or en dashes in any text file in the repository.
  8. Every worked-dialogues file is non-empty and every references file starts with a heading.
Exit code 0 only if all checks pass.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, ".claude", "skills")
problems = []
checked = 0


def bad(msg):
    problems.append(msg)


def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


skill_dirs = sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
if not skill_dirs:
    bad("no skills found")

for d in skill_dirs:
    path = os.path.join(SKILLS, d, "SKILL.md")
    if not os.path.isfile(path):
        bad(f"{d}: SKILL.md missing")
        continue
    text = open(path, encoding="utf-8").read()
    checked += 1
    fm = parse_frontmatter(text)
    if fm is None:
        bad(f"{d}: no frontmatter")
        continue
    name, desc = fm.get("name", ""), fm.get("description", "")
    if name != d:
        bad(f"{d}: name '{name}' does not match folder")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        bad(f"{d}: invalid name '{name}'")
    if not desc:
        bad(f"{d}: empty description")
    if len(desc) > 1024:
        bad(f"{d}: description is {len(desc)} chars (max 1024)")
    if "<" in desc or ">" in desc:
        bad(f"{d}: description contains angle brackets")
    if text.count("\n") + 1 > 500:
        bad(f"{d}: SKILL.md over 500 lines")
    for ref in set(re.findall(r"`((?:\.\./[a-z0-9-]+/)?references/[A-Za-z0-9_./-]+\.md)`", text)):
        if not os.path.isfile(os.path.normpath(os.path.join(SKILLS, d, ref))):
            bad(f"{d}: referenced file missing: {ref}")
    if d != "learning-coach-core" and "learning-modes.md" not in text:
        bad(f"{d}: does not point to learning-modes.md")
    if d != "learning-coach-core" and "learning-coach-core" not in text:
        bad(f"{d}: does not mention learning-coach-core")
    refdir = os.path.join(SKILLS, d, "references")
    if os.path.isdir(refdir):
        for fn in sorted(os.listdir(refdir)):
            body = open(os.path.join(refdir, fn), encoding="utf-8").read()
            if not body.strip():
                bad(f"{d}/references/{fn}: empty")
            elif not body.lstrip().startswith("#"):
                bad(f"{d}/references/{fn}: does not start with a heading")

# Helper scripts compile, and example files exist
core = os.path.join(SKILLS, "learning-coach-core")
for fn in sorted(os.listdir(os.path.join(core, "scripts"))) if os.path.isdir(os.path.join(core, "scripts")) else []:
    if fn.endswith(".py"):
        try:
            compile(open(os.path.join(core, "scripts", fn), encoding="utf-8").read(), fn, "exec")
        except SyntaxError as e:
            bad(f"scripts/{fn}: does not compile: {e}")
for fn in ("widget-demo-basic.html", "widget-demo-pointers.html", "ultra-puzzle-demo.html", "NOTICE.md", "LICENSE-CODE-MIT.txt"):
    if not os.path.isfile(os.path.join(core, "examples", fn)):
        bad(f"examples/{fn} missing")

# Dash check across text files
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in (".git", "__pycache__", "learning-record")]
    for fn in files:
        if fn.endswith((".md", ".py", ".txt", ".gitignore")) or fn == ".gitignore":
            p = os.path.join(base, fn)
            for i, line in enumerate(open(p, encoding="utf-8"), 1):
                if chr(0x2014) in line or chr(0x2013) in line:
                    bad(f"{os.path.relpath(p, ROOT)}:{i}: em dash or en dash")

print(f"Skills checked: {checked}")
if problems:
    print(f"FAILED with {len(problems)} problem(s):")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("All static checks passed.")
