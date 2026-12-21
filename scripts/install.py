#!/usr/bin/env python3
"""Universal Multi-Agent Skill Installer & System Prompt Exporter.

Installs the canonical skills in `skills/` into any AI coding agent's project
or global skills directory, or exports a single combined system prompt for web
chat agents without filesystem skill support.

Examples:
    python3 scripts/install.py --list
    python3 scripts/install.py --agent codex --scope global
    python3 scripts/install.py --agent antigravity --scope project
    python3 scripts/install.py --agent cursor --scope project
    python3 scripts/install.py --agent all --scope project --dry-run
    python3 scripts/install.py --export-prompt learning-method-prompt.md --subject calculus-coach
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_SRC = REPO_ROOT / "skills"

AGENT_TARGETS = {
    "antigravity": {
        "project": Path(".agents") / "skills",
        "global": Path.home() / ".gemini" / "config" / "skills",
        "note": "Google Antigravity (also auto-discovers skills/ via .agents/skills.json)",
    },
    "codex": {
        "project": Path(".agents") / "skills",
        "global": Path.home() / ".codex" / "skills",
        "note": "OpenAI Codex CLI and Codex App",
    },
    "claude": {
        "project": Path(".claude") / "skills",
        "global": Path.home() / ".claude" / "skills",
        "note": "Claude Code (backwards compatible)",
    },
    "cursor": {
        "project": Path(".cursor") / "skills",
        "global": Path.home() / ".cursor" / "skills",
        "note": "Cursor IDE",
    },
    "gemini": {
        "project": Path(".gemini") / "skills",
        "global": Path.home() / ".gemini" / "skills",
        "note": "Gemini CLI",
    },
    "copilot": {
        "project": Path(".github") / "skills",
        "global": Path.home() / ".copilot" / "skills",
        "note": "GitHub Copilot Coding Agent / VS Code",
    },
    "windsurf": {
        "project": Path(".windsurf") / "skills",
        "global": Path.home() / ".codeium" / "windsurf" / "skills",
        "note": "Windsurf IDE",
    },
    "cline": {
        "project": Path(".cline") / "skills",
        "global": Path.home() / ".cline" / "skills",
        "note": "Cline / Roo Code",
    },
    "opencode": {
        "project": Path(".opencode") / "skills",
        "global": Path.home() / ".config" / "opencode" / "skills",
        "note": "OpenCode CLI",
    },
}

REQUIRED_CORE = ["learning-coach-core", "interactive-artifact-ui"]


def available_skills():
    return sorted(
        d.name for d in SKILLS_SRC.iterdir()
        if d.is_dir() and (d / "SKILL.md").is_file()
    )


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:].lstrip()
    return text


def export_prompt(out_path: str, subject: str = ""):
    skills = available_skills()
    chosen = ["learning-coach-core", "interactive-artifact-ui"]
    if subject:
        if subject not in skills:
            sys.exit(f"Unknown subject skill '{subject}'. Available: {', '.join(skills)}")
        if subject not in chosen:
            chosen.append(subject)

    parts = [
        "# Learning Method Universal AI Tutor + Interactive Artifacts System Prompt",
        "",
        "Paste this prompt into ChatGPT Custom GPTs, Gemini Gems, Claude Projects, Open WebUI, DeepSeek, Poe, or any LLM chat client that does not read local SKILL.md folders.",
        "",
    ]
    for name in chosen:
        body = strip_frontmatter((SKILLS_SRC / name / "SKILL.md").read_text(encoding="utf-8"))
        parts.append(f"---\n\n{body.strip()}\n")

    arch = (SKILLS_SRC / "interactive-artifact-ui" / "references" / "artifact-architecture.md").read_text(encoding="utf-8")
    parts.append(f"---\n\n{arch.strip()}\n")

    combined = "\n".join(parts)
    if out_path == "-":
        print(combined)
    else:
        Path(out_path).write_text(combined, encoding="utf-8", newline="\n")
        print(f"Exported single-file prompt ({len(combined):,} chars) to {out_path}")


def install_into(target_dir: Path, selected, method: str, dry_run: bool, uninstall: bool):
    if not dry_run and not uninstall:
        target_dir.mkdir(parents=True, exist_ok=True)
    for name in selected:
        src = SKILLS_SRC / name
        dst = target_dir / name
        if uninstall:
            if dst.is_symlink() or dst.is_file():
                print(f"  remove {dst}")
                if not dry_run:
                    dst.unlink()
            elif dst.is_dir():
                print(f"  remove {dst}")
                if not dry_run:
                    shutil.rmtree(dst)
            continue

        action = "symlink" if method == "symlink" else "copy"
        print(f"  {action:7s} {name:30s} -> {dst}")
        if dry_run:
            continue
        if dst.is_symlink() or dst.is_file():
            dst.unlink()
        elif dst.is_dir():
            shutil.rmtree(dst)
        if method == "symlink":
            try:
                os.symlink(src.resolve(), dst, target_is_directory=True)
                continue
            except OSError:
                print(f"    (symlink not permitted, falling back to copy for {name})")
        shutil.copytree(src, dst)


def main():
    parser = argparse.ArgumentParser(description="Install Learning Method skills for any AI agent.")
    parser.add_argument("--list", action="store_true", help="List supported agents and available skills.")
    parser.add_argument(
        "--agent",
        choices=list(AGENT_TARGETS.keys()) + ["all", "custom"],
        help="Target AI agent (or 'all' / 'custom').",
    )
    parser.add_argument("--scope", choices=["project", "global"], default="project", help="Project or global install.")
    parser.add_argument("--project-dir", default=".", help="Project root for --scope project (default current dir).")
    parser.add_argument("--target", help="Explicit destination directory when using --agent custom.")
    parser.add_argument("--method", choices=["copy", "symlink"], default="copy", help="Copy or symlink skill folders.")
    parser.add_argument("--skills", help="Comma-separated skill names (core + artifact UI are always included).")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without modifying files.")
    parser.add_argument("--uninstall", action="store_true", help="Remove installed Learning Method skills from target.")
    parser.add_argument("--export-prompt", help="Export a single combined system prompt file (or '-' for stdout).")
    parser.add_argument("--subject", default="", help="Optional subject skill to bundle with --export-prompt.")
    args = parser.parse_args()

    all_skills = available_skills()

    if args.list:
        print("Available skills:")
        for s in all_skills:
            print(f"  - {s}")
        print("\nSupported agents:")
        for k, v in AGENT_TARGETS.items():
            print(f"  - {k:12s} project={v['project']}  global={v['global']}  ({v['note']})")
        return

    if args.export_prompt:
        export_prompt(args.export_prompt, args.subject)
        return

    if not args.agent:
        parser.error("Provide --agent <name>, --list, or --export-prompt <file>.")

    if args.skills:
        req = [s.strip() for s in args.skills.split(",") if s.strip()]
        for s in req:
            if s not in all_skills:
                sys.exit(f"Unknown skill '{s}'. Available: {', '.join(all_skills)}")
        selected = sorted(set(req + REQUIRED_CORE))
    else:
        selected = all_skills

    targets = []
    if args.agent == "custom":
        if not args.target:
            parser.error("--target is required when using --agent custom.")
        targets.append(("custom", Path(args.target)))
    else:
        agent_names = list(AGENT_TARGETS.keys()) if args.agent == "all" else [args.agent]
        seen = set()
        proj_root = Path(args.project_dir).resolve()
        for a in agent_names:
            t = AGENT_TARGETS[a][args.scope]
            resolved = (proj_root / t) if args.scope == "project" else t
            key = str(resolved)
            if key not in seen:
                seen.add(key)
                targets.append((a, resolved))

    mode_label = "DRY RUN - " if args.dry_run else ""
    verb = "Uninstalling" if args.uninstall else "Installing"
    for label, dest in targets:
        print(f"{mode_label}{verb} {len(selected)} skills for [{label}] -> {dest}")
        install_into(dest, selected, args.method, args.dry_run, args.uninstall)

    print("Done.")


if __name__ == "__main__":
    main()
