"""Leitura, validacao e escrita da maquina de estado STATE.md (stdlib pura)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re

DEFAULT_GATES: dict[str, str] = {
    "gate_1_design": "PENDING",
    "gate_2_lit_rigor": "PENDING",
    "gate_a_empirical_in": "PENDING",
    "gate_3_results": "PENDING",
    "gate_human_voice": "PENDING",
    "gate_b_manuscript_in": "PENDING",
    "gate_4_submission": "PENDING",
}

ALLOWED_GATE_VALUES: dict[str, set[str]] = {
    "gate_1_design": {"PENDING", "APPROVED"},
    "gate_2_lit_rigor": {"PENDING", "APPROVED"},
    "gate_a_empirical_in": {"PENDING", "PASS", "VETO"},
    "gate_3_results": {"PENDING", "APPROVED"},
    "gate_human_voice": {"PENDING", "COMPLETED"},
    "gate_b_manuscript_in": {"PENDING", "PASS", "VETO"},
    "gate_4_submission": {"PENDING", "APPROVED"},
}

VALID_LANGUAGES = {"pt-BR", "en-US"}

DEFAULT_BODY = """## Decisões Arquiteturais do Artigo
- (Registrar decisões metodológicas travadas pelo autor)

## Pendências / Histórico de Vetos (`IN`)
- Nenhuma pendência registrada.
"""


@dataclass
class PaperState:
    paper_id: str = "novo-artigo-2026"
    title: str = "TBD"
    language: str = "pt-BR"
    target_journal: str = "TBD"
    jel_codes: list[str] = field(default_factory=list)
    active_domains: list[str] = field(default_factory=list)
    current_phase: int = 1
    gates: dict[str, str] = field(default_factory=lambda: dict(DEFAULT_GATES))
    body: str = DEFAULT_BODY


def _strip_yaml_comment(raw: str) -> str:
    in_quote: str | None = None
    for idx, ch in enumerate(raw):
        if ch in ('"', "'"):
            if in_quote is None:
                in_quote = ch
            elif in_quote == ch:
                in_quote = None
        elif ch == "#" and in_quote is None:
            return raw[:idx].rstrip()
    return raw.strip()


def _parse_scalar(val: str) -> str:
    cleaned = _strip_yaml_comment(val).strip()
    if len(cleaned) >= 2 and cleaned[0] == cleaned[-1] and cleaned[0] in ('"', "'"):
        return cleaned[1:-1]
    return cleaned


def _parse_inline_list(val: str) -> list[str]:
    cleaned = _strip_yaml_comment(val).strip()
    if not (cleaned.startswith("[") and cleaned.endswith("]")):
        return [ _parse_scalar(cleaned) ] if cleaned else []
    inner = cleaned[1:-1].strip()
    if not inner:
        return []
    return [_parse_scalar(item) for item in inner.split(",") if _parse_scalar(item)]


def load_state(state_path: Path) -> PaperState:
    if not state_path.is_file():
        raise FileNotFoundError(f"STATE.md não encontrado em {state_path}")
    content = state_path.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", content, flags=re.DOTALL)
    if not match:
        raise ValueError(f"Frontmatter YAML ausente ou inválido em {state_path}")

    fm_block, body = match.group(1), match.group(2).lstrip("\r\n")
    state = PaperState(body=body if body.strip() else DEFAULT_BODY)
    in_gates = False

    for raw_line in fm_block.splitlines():
        if not _strip_yaml_comment(raw_line):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = _strip_yaml_comment(raw_line).strip()
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        key = key.strip()
        raw_val = raw_val.strip()

        if indent == 0:
            in_gates = key == "gates"
            if in_gates:
                continue
            if key == "paper_id":
                state.paper_id = _parse_scalar(raw_val)
            elif key == "title":
                state.title = _parse_scalar(raw_val)
            elif key == "language":
                state.language = _parse_scalar(raw_val)
            elif key == "target_journal":
                state.target_journal = _parse_scalar(raw_val)
            elif key == "jel_codes":
                state.jel_codes = _parse_inline_list(raw_val)
            elif key == "active_domains":
                state.active_domains = [d.upper() for d in _parse_inline_list(raw_val)]
            elif key == "current_phase":
                state.current_phase = int(_parse_scalar(raw_val))
        elif in_gates:
            state.gates[key] = _parse_scalar(raw_val).upper()

    return state


def validate_state(state: PaperState, valid_domains: set[str] | None = None) -> list[str]:
    errors: list[str] = []
    if state.language not in VALID_LANGUAGES:
        errors.append(f"Idioma inválido '{state.language}' (permitidos: {sorted(VALID_LANGUAGES)}).")
    if len(state.active_domains) > 2:
        errors.append(f"Máximo de 2 domínios ativos permitido (encontrados: {state.active_domains}).")
    if valid_domains is not None:
        unknown = [d for d in state.active_domains if d not in valid_domains]
        if unknown:
            errors.append(f"Domínio(s) desconhecido(s): {unknown} (instalados: {sorted(valid_domains)}).")
    if not (1 <= state.current_phase <= 7):
        errors.append(f"current_phase fora do intervalo 1..7: {state.current_phase}.")
    for gate_name, allowed in ALLOWED_GATE_VALUES.items():
        actual = state.gates.get(gate_name)
        if actual not in allowed:
            errors.append(f"Gate '{gate_name}' com estado inválido '{actual}' (permitidos: {sorted(allowed)}).")
    return errors


def dump_state(state: PaperState, state_path: Path) -> None:
    jel_fmt = "[" + ", ".join(f'"{c}"' for c in state.jel_codes) + "]"
    dom_fmt = "[" + ", ".join(f'"{d.upper()}"' for d in state.active_domains) + "]"
    lines = [
        "---",
        f'paper_id: "{state.paper_id}"',
        f'title: "{state.title}"',
        f'language: "{state.language}" # pt-BR | en-US',
        f'target_journal: "{state.target_journal}"',
        f"jel_codes: {jel_fmt}",
        f"active_domains: {dom_fmt} # max 2 domain skills",
        f"current_phase: {state.current_phase}",
        "",
        "gates:",
        f'  gate_1_design: "{state.gates["gate_1_design"]}"          # PENDING | APPROVED',
        f'  gate_2_lit_rigor: "{state.gates["gate_2_lit_rigor"]}"       # PENDING | APPROVED',
        f'  gate_a_empirical_in: "{state.gates["gate_a_empirical_in"]}"    # PENDING | PASS | VETO',
        f'  gate_3_results: "{state.gates["gate_3_results"]}"         # PENDING | APPROVED',
        f'  gate_human_voice: "{state.gates["gate_human_voice"]}"       # PENDING | COMPLETED',
        f'  gate_b_manuscript_in: "{state.gates["gate_b_manuscript_in"]}"   # PENDING | PASS | VETO',
        f'  gate_4_submission: "{state.gates["gate_4_submission"]}"      # PENDING | APPROVED',
        "---",
        "",
        state.body.rstrip(),
        "",
    ]
    state_path.write_text("\n".join(lines), encoding="utf-8")
