---
name: sample-skill
description: A demo skill showing the standard folder structure for Agent Skills (tools, knowledge, scripts, references). Use as a starting template for new skills.
---

# Sample Skill

This is a demonstration skill that illustrates the standard layout for an Agent Skill bundle. Replace this content with the actual instructions, workflows, and behaviors your skill should provide.

## When to use this skill

Describe the triggers that should cause an agent to load this skill. Be specific — list the user phrases, file types, or task shapes that match.

## Workflow

1. **Step one** — what the agent should do first.
2. **Step two** — the next action, including any tools to call.
3. **Step three** — how to verify the result and report back.

## Folder layout

- `tools/` — executable helpers or tool definitions the skill exposes.
- `knowledge/` — reference documents, domain notes, and examples the agent reads as needed.
- `scripts/` — runnable scripts (Python, shell, etc.) the skill invokes.
- `references/` — longer-form docs, specs, or external material linked from the skill.

## Notes

Keep `SKILL.md` concise. Push detailed reference material into `knowledge/` or `references/` and link to it from here so the agent only loads what it needs.
