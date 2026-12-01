#!/usr/bin/env python3
"""Install repository-owned skills into a supported local skill directory."""
import argparse
import hashlib
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESTINATIONS = {"codex": Path.home() / ".codex" / "skills", "claude": Path.home() / ".claude" / "skills", "agents": Path.home() / ".agents" / "skills"}

def files_equal(source, target):
    a = sorted(p.relative_to(source) for p in source.rglob("*") if p.is_file())
    b = sorted(p.relative_to(target) for p in target.rglob("*") if p.is_file()) if target.exists() else []
    if a != b:
        return False
    return all(hashlib.sha256((source / rel).read_bytes()).digest() == hashlib.sha256((target / rel).read_bytes()).digest() for rel in a)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "install"])
    parser.add_argument("--platform", choices=DESTINATIONS, default="codex")
    parser.add_argument("--update", action="store_true", help="Update repository-owned skills already installed")
    args = parser.parse_args()
    destination = DESTINATIONS[args.platform]
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    for source in skills:
        target = destination / source.name
        if args.action == "check":
            state = "missing" if not target.exists() else "current" if files_equal(source, target) else "different"
            print(f"{source.name}: {state}")
            continue
        if target.exists():
            if files_equal(source, target):
                print(f"{source.name}: current")
                continue
            if not args.update:
                print(f"{source.name}: exists; use --update to replace")
                continue
            if source.name not in {"skill-catalog-guide"}:
                raise SystemExit(f"Refusing to update unowned skill: {source.name}")
            shutil.rmtree(target)
        destination.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target)
        print(f"{source.name}: installed to {target}")

if __name__ == "__main__":
    main()
