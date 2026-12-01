# Veto Demo (`examples/veto-demo/`)

Intentionally broken mini-manuscript used by CI and local demonstrations to verify that `ceteris check` deterministically emits `VETO` (exit code `1`) on:
1. Orphan citation `\cite{silva2024fake}` absent from `paper/refs.bib`.
2. Unresolved `% [REESCRITA HUMANA | ...]` marker in `paper/sections/03_method.tex`.
3. AI lexical clichés in `paper/sections/01_intro.tex`.

Run from repository root:
```bash
ceteris check --root examples/veto-demo
```
