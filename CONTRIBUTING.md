# Contributing

Thanks for helping improve IS Design.

## Contribution expectations

- Keep the project language English; Arabic documentation may accompany it.
- Use clear, imperative instructions in `SKILL.md` files.
- Keep each skill focused on one responsibility and state when it should not be used.
- Use exact lowercase kebab-case IDs matching the containing folder.
- Link related skills by exact ID and keep dependencies acyclic where practical.
- Point to **printed** book pages, not PDF viewer page indices. Add a page pointer only when the topic location is known.
- Write original explanations. Do not commit textbook scans, screenshots, long quotations, or copied tables/figures.
- Distinguish textbook-grounded guidance from clearly labeled modern engineering extensions.
- Add or update tests when changing the skill graph, references, templates, or validation rules.

## Local checks

```bash
python scripts/validate_project.py
python -m unittest discover -s tests -v
```

## Pull request checklist

- [ ] Skill frontmatter is valid and name matches directory.
- [ ] Related skills exist and are correctly referenced.
- [ ] Book references identify chapter and printed page range.
- [ ] No copyrighted source material was copied into the change.
- [ ] Templates and examples use fictional data.
- [ ] Validation script and tests pass.
