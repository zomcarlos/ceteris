## Summary
Describe what this PR changes and why.

## Type of Change
- [ ] New Domain Skill (`.agents/skills/domain-<slug>/SKILL.md`)
- [ ] Deterministic Script improvement (`tools/`)
- [ ] Core Skill / Governance refinement (`.agents/skills/ceteris-*` or `AGENTS.md`)
- [ ] Documentation / Examples

## Validation Checklist
- [ ] `python3 tools/check_env.py --skip-network` passes (`DOCTOR RESULT: HEALTHY`)
- [ ] `python3 -m unittest discover -s tools/tests -v` passes
- [ ] `python3 tools/check_integrity.py` passes on repository root (`VERDICT: PASS`)
- [ ] `python3 tools/check_integrity.py --root examples/veto-demo` exits with `1` (`VERDICT: VETO`)
- [ ] No paid APIs or external runtime dependencies introduced
