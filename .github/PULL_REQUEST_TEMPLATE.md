## Summary
Describe what this PR changes and why.

## Type of Change
- [ ] New Domain Skill (`.agent/skills/<code-slug>/SKILL.md`)
- [ ] CLI / Deterministic Tool improvement (`ceteris/` or `tools/`)
- [ ] Core Skill / Workflow refinement
- [ ] Documentation / Examples

## Validation Checklist
- [ ] `ceteris skills validate` passes with 0 errors
- [ ] `python -m unittest discover -s tools/tests -v` passes
- [ ] `ceteris check` passes on repository root (`VERDICT: PASS`)
- [ ] `ceteris check --root examples/veto-demo` exits with `1` (`VERDICT: VETO`)
- [ ] No paid APIs or external runtime dependencies added to `pyproject.toml`
