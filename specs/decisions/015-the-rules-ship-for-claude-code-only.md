# 015. The rules ship for Claude Code only

Decided: 2026-12-22

---

## The problem

The rules had a second copy for Codex, `codex/AGENTS.md`. Every rule change went into both copies, and a unit test held them together. No eval ever ran the Codex copy.

---

## The choice

The owner had the Codex copy deleted. Its install steps, its unit test, its goal R1 and the guideline "One set of rules serves every agent" went with it, since each existed for the second copy.

---

## Not chosen

2 other ways:

- **Restore the copy and keep it in step**: the agent's proposal, turned down by the owner.
- **Keep the guideline without the copy**: nothing would check it.

---

## Consequences

A rule may now name a feature of Claude Code. A reader on another agent finds the last copy in version 0.2.1.
