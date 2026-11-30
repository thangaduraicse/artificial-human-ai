# Artificial Human AI Platform — Context Pack

## Place these files in your project repository

```text
your-project/
├── CLAUDE.md
├── AGENTS.md
└── docs/
    └── ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md
```

## Use with Claude Code

1. Copy `CLAUDE.md` to the repository root.
2. Copy `docs/ARTIFICIAL_HUMAN_AI_MASTER_REQUIREMENTS.md` into the repository's `docs/` folder.
3. Start Claude Code from the repository root.
4. Ask it to read the master requirements and first produce a feasibility/research plan. Do not ask it to code the whole platform immediately.

Claude Code uses `CLAUDE.md` as project context. The root file instructs it to read the detailed specification before each meaningful task.

## Use with OpenAI Codex

Keep `AGENTS.md` at the repository root. Codex uses `AGENTS.md` as project instructions. It points to the same detailed requirements document.

## Recommended first instruction

"Read the full master requirements. Do not write implementation code yet. Produce a requirements gap analysis, research plan, dependency map, architecture alternatives for the individual-brain/shared-brain design, CPU feasibility plan, risk register and proposed Phase 0 acceptance criteria. Cite sources and clearly distinguish established science from hypotheses."
