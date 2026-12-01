---
name: skill-catalog-guide
description: Help the user choose an installed Codex skill by matching their task to the local inventory, checking prerequisites, and naming the best fit. Use when the user asks which skill to use or what installed skills can do.
---

# Skill Catalog Guide

1. Read `inventory/installed-skills.csv` from this repository when available. If the file is unavailable, inspect the current Codex skills directory.
2. Match the user's intended output to the most specific relevant skill. Give at most three options and explain the difference briefly.
3. Read the selected skill's own `SKILL.md` before using it. Verify any required app, package, model, credential, or service.
4. Treat entries in the inventory as historical records. Check that the skill still exists locally before saying it is installed.
5. Do not install, update, publish, or run external services merely because a catalog entry mentions them.
