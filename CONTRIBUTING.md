# Contributing

Contributions are welcome if they improve the skill's reliability, clarity, or research-integrity safeguards.

## Good Contributions

- Better target-journal audit rules.
- Clearer Chinese EI/core prose patterns.
- Safer claim-boundary language.
- More robust PDF/DOCX source checks.
- Tests for `audit_sources.py`.
- New engineering-domain case packs that do not leak private data.

## Avoid

- Adding private manuscript paths, author names, reviewer comments, or unpublished data.
- Adding rules that encourage fabricated experiments, citations, p-values, or reviewer responses.
- Expanding `SKILL.md` with details that should live in `references/`.
- Adding network calls or credential handling to `audit_sources.py`.
- Bundling repository docs into the `.skill` package.

## Development Workflow

1. Edit the smallest relevant file.
2. Run:

```bash
python -m unittest discover -s tests -v
```

3. Validate the skill:

```bash
python path/to/quick_validate.py ei-cn-core-paper
```

4. Repackage if skill files changed:

```bash
python path/to/package_skill.py ei-cn-core-paper dist
```

5. Confirm the package contains only skill runtime files:

```text
ei-cn-core-paper/SKILL.md
ei-cn-core-paper/references/*
ei-cn-core-paper/scripts/*
```

## Style

- Keep `SKILL.md` concise.
- Put detailed task rules in one-hop files under `references/`.
- Prefer concrete checks and templates over generic advice.
- State uncertainty and evidence boundaries explicitly.
