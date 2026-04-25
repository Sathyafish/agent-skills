# Agent Skills

Demo repository showing the standard folder structure for an Agent Skill bundle, with sample files in each folder.

## Layout

```
agent-skills/
└── sample-skill/
    ├── SKILL.md              # entry point — frontmatter (name, description) + instructions
    ├── tools/                # tool definitions or wrappers the skill exposes
    │   └── example_tool.md
    ├── knowledge/            # domain notes, glossaries, business rules
    │   └── domain_notes.md
    ├── scripts/              # runnable helpers (shell, python, etc.)
    │   ├── example_script.sh
    │   └── example_script.py
    └── references/           # long-form specs and external material
        └── further_reading.md
```

## Folder purpose

| Folder | What goes here |
| --- | --- |
| `SKILL.md` | The canonical entry point. YAML frontmatter declares `name` and `description`; the body describes when to use the skill and the workflow. Keep it concise. |
| `tools/` | Definitions for tools the skill exposes — inputs, outputs, examples. |
| `knowledge/` | Reference material the agent loads on demand (domain rules, glossaries, examples). |
| `scripts/` | Executable helpers the skill invokes (made executable with `chmod +x`). |
| `references/` | Longer-form documents the agent links to but rarely needs to read in full. |

## Using this template

1. Copy `sample-skill/` to a new folder named after your skill.
2. Update the frontmatter `name` and `description` in `SKILL.md` — the description is what an agent matches against to decide whether to load the skill, so be specific about triggers.
3. Replace the sample files in each subfolder with the real tools, knowledge, scripts, and references your skill needs.
4. Delete any folders you don't need — only `SKILL.md` is required.

## Notes

- `SKILL.md` is loaded into context when the skill activates; everything under `knowledge/` and `references/` is read on demand. Push detail out of `SKILL.md` to keep activation cheap.
- Scripts in `scripts/` should be marked executable so the agent can run them directly.
