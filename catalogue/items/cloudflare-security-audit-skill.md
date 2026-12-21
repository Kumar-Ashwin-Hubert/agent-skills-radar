---
layout: pick
title: security-audit (Cloudflare)
type: Skill
status: want-to-try
priority: medium
rating:
link: https://github.com/cloudflare/security-audit-skill
repo: cloudflare/security-audit-skill
platforms: [Claude Code, GitHub Copilot, Codex, OpenCode]
category: Security
tags: [security-audit, threat-model, code-review, ci, sarif]
found_via:
date_found: 2026-12-22
date_tried:
---

## What it does
Turns a coding agent into a security auditor: a full audit of a codebase, a security review of each change against that audit's baseline (for CI), a draft threat model file, or a deeper six-phase audit with isolated agents that try to disprove each finding.

## Why I saved it
Cloudflare's own audit skill, the seed of their vulnerability harness. Diff review against a baseline could work as a PR check.

## Before trying
- Needs an agent with sub-agents, Node.js 18+ and git. Install by copying `skills/security-audit` into the agent's skills folder (for GitHub Copilot: `~/.copilot/skills/` or `.github/skills/`).
- Run the agent in a disposable container or VM, started *outside* the repo being audited. The README calls Docker in WSL2 the Windows route.
- Cost/time per the README: a medium repo takes about 1–2.5 h and $17–51 at medium effort; a small repo 20–40 min.
- Findings come from reading code, not running it: treat them as leads. Two runs find different defects.
- GitHub Copilot is supported but "not tested by the maintainers"; Claude Code and OpenCode were tested.

## My verdict


## Notes & learnings


## Ideas to use it for
- 
