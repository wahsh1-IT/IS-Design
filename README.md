# IS Design - Systems Analysis & Design Engineering Skills

**A modular, reference-aware Agent Skills toolkit for OpenCode.**

## Portable across agent tools

IS Design follows the open Agent Skills folder format (`SKILL.md`). It is not an OpenCode-only project. The repository includes `.agents/skills/`, `.claude/skills/`, and `.opencode/skills/` copies, plus a Python installer for other documented discovery paths. Compatibility depends on each agent's Agent Skills support and discovery configuration; no single skill format guarantees identical behavior across every agent. See [INSTALL.md](INSTALL.md).

IS Design helps an AI agent work through the systems development life cycle (SDLC): project selection and planning, requirements discovery, process and data modeling, database design, forms and reports, interfaces and dialogues, distributed/Internet architecture, implementation, testing, deployment, and maintenance.

It is designed as an engineering workflow, not a collection of visual-style prompts. It asks the agent to establish the problem, trace design decisions to requirements, select only the needed specialist skills, document assumptions, and verify deliverables with evidence.

## What is included

- **17 independent skills** under `.opencode/skills/`, each with its own `SKILL.md`.
- A primary orchestrator skill: `is-design-engineer`.
- Shared reference notes and **14 original chapter guides** with printed-page navigation for all 14 chapters of *Modern Systems Analysis and Design*, 8th edition.
- Decision matrices, reusable specification templates, examples, and a review checklist.
- A chapter-to-skill coverage matrix and dependency map showing which specialist skills should be loaded together.
- A zero-dependency Python validator, automated structure tests, and a GitHub Actions workflow.
- English project documentation plus an Arabic quick-start guide.

## Book reference and copyright

The reference map points to the **printed page numbers** in:

> Joseph S. Valacich, Joey F. George, and Jeffrey A. Hoffer, *Modern Systems Analysis and Design*, 8th Edition, Pearson, 2017.

The book remains the property of its copyright holders. This repository does **not** include the book, page scans, figures, tables, or long reproduced passages. The guidance in this repository is an independently written synthesis and practical workflow. Readers should consult a lawfully obtained copy of the book for the underlying explanations and examples. IS Design is an independent community project and is not affiliated with or endorsed by Pearson or the authors.

## Install in an OpenCode project

### Option A - Copy the skills into a project

Copy the `.opencode/skills/` directory from this repository into the root of the target project. The resulting structure should be:

```text
<your-project>/
└── .opencode/
    └── skills/
        ├── is-design-engineer/
        │   └── SKILL.md
        ├── requirements-engineering/
        │   └── SKILL.md
        └── ...
```

Then ask OpenCode to use `@is-design-engineer` for systems analysis or design tasks.

### Option B - Keep this repository separate

Add the path to this repository's `.opencode/skills` directory to the `skills` array in the target project's `opencode.json` or `opencode.jsonc`. Example (adjust the relative path):

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["../IS-Design/.opencode/skills"]
}
```

OpenCode's skill discovery and configuration behavior can evolve. Check the official [OpenCode Skills documentation](https://opencode.ai/docs/skills) if your installed version behaves differently.

See [INSTALL.md](INSTALL.md) for PowerShell and shared-install instructions.

## How to use it

- Start a broad system project with `@is-design-engineer`.
- For a narrowly scoped task, call the relevant skill directly, for example `@forms-reports-design`, `@conceptual-data-modeling`, or `@implementation-testing-deployment`.
- Ask the agent to produce a **design specification before code** when the task spans multiple subsystems.
- Ask for a **design review** after implementation and require evidence for each pass/fail result.

Example prompt:

> Use `@is-design-engineer`. I need a system for managing a small clinic. Begin with stakeholder and requirements analysis. Do not write application code until the business rules, process models, conceptual data model, database design, screen/report inventory, and acceptance criteria have been reviewed.

## Engineering principles

1. Understand the organization, people, tasks, and constraints before choosing technology.
2. Distinguish confirmed facts, assumptions, decisions, and open questions.
3. Keep process models, data models, business rules, interfaces, and reports consistent.
4. Choose a development approach that matches uncertainty, risk, and organizational context.
5. Normalize logical data structures before considering deliberate physical denormalization.
6. Design forms, reports, interfaces, and dialogues for the users and tasks they support.
7. Validate data at the right boundaries and provide useful feedback and recovery.
8. Treat security, privacy, accessibility, operational support, and maintenance as design concerns, not afterthoughts.
9. Prototype and assess usability before committing to expensive implementation.
10. Never claim that a design or test passed without observable evidence.

## Repository layout

```text
.opencode/skills/       # Independent, on-demand specialist skills
references/             # Shared book map, methods, decision matrices
examples/                # Original illustrative end-to-end examples
templates/                # Reusable engineering artefacts
scripts/                 # Validation tooling
tests/                    # Automated structure checks
```

## Validation

Requires Python 3.9+ and only the Python standard library:

```bash
python scripts/validate_project.py
python -m unittest discover -s tests -v
```

The validator checks skill frontmatter, directory/name alignment, internal skill dependencies, reference paths, and basic repository consistency. It does not run OpenCode itself or certify that a particular model will always select skills correctly.

## Scope and limitations

IS Design provides structured guidance; it cannot replace stakeholder access, domain expertise, security review, legal/compliance advice, or production testing. It should not invent business rules, infer functional dependencies from a small sample alone, or choose a stack without constraints. Where requirements are unclear, it records uncertainty and asks focused questions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions should add original guidance, accurate book-page pointers, examples, and tests. Do not upload copyrighted book pages or reproduce long passages.

## License

The original files in this repository are licensed under the MIT License. This license does not apply to the referenced textbook or third-party assets.
