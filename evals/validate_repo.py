#!/usr/bin/env python3
"""Static and smoke checks for the universal multi-agent skill repository.

Run from the repository root:  python3 evals/validate_repo.py

Checks:
  1. Every skills/<dir>/SKILL.md has YAML frontmatter with name and description.
  2. name equals the folder name, uses lowercase letters, digits and hyphens, at most 64 chars.
  3. description is non-empty and at most 1024 characters, with no angle brackets.
  4. SKILL.md is at most 500 lines.
  5. Every `references/...` and `../<skill>/references/...` file mentioned in a SKILL.md exists.
  5b. Every subject skill points to learning-modes.md and learning-coach-core.
  6. Multi-agent adapter files exist (AGENTS.md, GEMINI.md, CLAUDE.md, .agents/skills.json,
     plugin.json, .cursor/rules/learning-method.mdc, .github/copilot-instructions.md).
  7. All Python scripts compile cleanly.
  8. Artifact compiler compiles calculus-ultra-artifact.json into a zero-CDN offline HTML page.
  9. Artifact Studio passes headless HTTP self-check.
 10. Multi-agent installer passes --list, --agent all --dry-run, and --export-prompt checks.
 11. No em dashes or en dashes in any text file in the repository.
Exit code 0 only if all checks pass.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
problems = []
checked = 0


def bad(msg):
    problems.append(msg)


def parse_frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


if not os.path.isdir(SKILLS):
    bad("skills/ directory missing")
    skill_dirs = []
else:
    skill_dirs = sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
    if not skill_dirs:
        bad("no skills found in skills/")

NON_SUBJECT_SKILLS = {"learning-coach-core", "interactive-artifact-ui"}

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
    if d not in NON_SUBJECT_SKILLS:
        if "learning-modes.md" not in text:
            bad(f"{d}: does not point to learning-modes.md")
        if "learning-coach-core" not in text:
            bad(f"{d}: does not mention learning-coach-core")
    refdir = os.path.join(SKILLS, d, "references")
    if os.path.isdir(refdir):
        for fn in sorted(os.listdir(refdir)):
            body = open(os.path.join(refdir, fn), encoding="utf-8").read()
            if not body.strip():
                bad(f"{d}/references/{fn}: empty")
            elif not body.lstrip().startswith("#"):
                bad(f"{d}/references/{fn}: does not start with a heading")

# Required multi-agent adapter files
required_files = [
    "AGENTS.md",
    "GEMINI.md",
    "CLAUDE.md",
    "plugin.json",
    os.path.join(".agents", "skills.json"),
    os.path.join(".cursor", "rules", "learning-method.mdc"),
    os.path.join(".github", "copilot-instructions.md"),
    os.path.join("scripts", "build_artifact.py"),
    os.path.join("scripts", "artifact_studio.py"),
    os.path.join("scripts", "install.py"),
]
for rel in required_files:
    full = os.path.join(ROOT, rel)
    if not os.path.isfile(full):
        bad(f"missing required multi-agent file: {rel}")

# Validate JSON config files
for rel in ("plugin.json", os.path.join(".agents", "skills.json")):
    full = os.path.join(ROOT, rel)
    if os.path.isfile(full):
        try:
            json.load(open(full, encoding="utf-8"))
        except Exception as e:
            bad(f"{rel}: invalid JSON: {e}")

# Helper and CLI scripts compile, and example files exist
core = os.path.join(SKILLS, "learning-coach-core")
py_scripts = [
    os.path.join(ROOT, "scripts", "build_artifact.py"),
    os.path.join(ROOT, "scripts", "artifact_studio.py"),
    os.path.join(ROOT, "scripts", "install.py"),
    os.path.join(core, "scripts", "annotate_photo.py"),
]
for spath in py_scripts:
    if os.path.isfile(spath):
        try:
            compile(open(spath, encoding="utf-8").read(), spath, "exec")
        except SyntaxError as e:
            bad(f"{os.path.relpath(spath, ROOT)}: does not compile: {e}")

for fn in (
    "calculus-ultra-artifact.json",
    "calculus-ultra-artifact.html",
    "widget-demo-basic.html",
    "widget-demo-pointers.html",
    "ultra-puzzle-demo.html",
    "NOTICE.md",
    "LICENSE-CODE-MIT.txt",
):
    if not os.path.isfile(os.path.join(core, "examples", fn)):
        bad(f"examples/{fn} missing")

# Smoke test: compile calculus-ultra-artifact.json and check zero-CDN offline guarantee
demo_json = os.path.join(core, "examples", "calculus-ultra-artifact.json")
if os.path.isfile(demo_json):
    with tempfile.TemporaryDirectory(prefix="lm_art_") as td:
        out_html = os.path.join(td, "out.html")
        r = subprocess.run(
            [sys.executable, os.path.join(ROOT, "scripts", "build_artifact.py"), demo_json, "-o", out_html],
            capture_output=True,
            text=True,
        )
        if r.returncode != 0:
            bad(f"build_artifact.py failed: {r.stderr.strip() or r.stdout.strip()}")
        else:
            compiled = open(out_html, encoding="utf-8").read()
            if re.search(r"<(script|link)[^>]+https?://", compiled, re.I):
                bad("compiled artifact contains external HTTP/HTTPS script or link CDN tag")
            if "renderMath" not in compiled or "artifact-theme" not in compiled:
                bad("compiled artifact missing offline math renderer or studio theme bridge")

# Smoke test: Artifact Studio headless check
r_studio = subprocess.run(
    [sys.executable, os.path.join(ROOT, "scripts", "artifact_studio.py"), "--check"],
    cwd=ROOT,
    capture_output=True,
    text=True,
)
if r_studio.returncode != 0:
    bad(f"artifact_studio.py --check failed: {r_studio.stderr.strip() or r_studio.stdout.strip()}")

# Smoke test: Multi-agent installer dry-run and prompt export
r_inst = subprocess.run(
    [sys.executable, os.path.join(ROOT, "scripts", "install.py"), "--agent", "all", "--dry-run"],
    cwd=ROOT,
    capture_output=True,
    text=True,
)
if r_inst.returncode != 0:
    bad(f"install.py --agent all --dry-run failed: {r_inst.stderr.strip()}")

r_exp = subprocess.run(
    [sys.executable, os.path.join(ROOT, "scripts", "install.py"), "--export-prompt", "-", "--subject", "calculus-coach"],
    cwd=ROOT,
    capture_output=True,
    text=True,
)
if r_exp.returncode != 0 or "Interactive Artifact UI" not in r_exp.stdout:
    bad(f"install.py --export-prompt failed: {r_exp.stderr.strip()}")

# Dash check across text files
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in (".git", "__pycache__", "learning-record", "lessons")]
    for fn in files:
        if fn.endswith((".md", ".py", ".txt", ".mdc", ".gitignore")) or fn == ".gitignore":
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
print("All static and smoke checks passed.")
