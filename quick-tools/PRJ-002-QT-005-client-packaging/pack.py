"""Carrega a configuracao de um cliente e aponta os caminhos do laboratorio."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

HERE = Path(__file__).resolve().parent
CLIENTS_DIR = HERE / "clients"


def _parse_simple_yaml(text: str) -> Dict[str, Any]:
    data: Dict[str, Any] = {}
    current_list = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line or line.strip().startswith("#"):
            continue
        if line.startswith("  - "):
            if current_list is None:
                raise ValueError("lista sem chave")
            data[current_list].append(line[4:].strip())
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if value == "":
            data[key] = []
            current_list = key
        else:
            data[key] = value
            current_list = None
    return data


def load_client(client_id: str) -> Dict[str, Any]:
    path = CLIENTS_DIR / f"{client_id}.yaml"
    if not path.exists():
        raise FileNotFoundError(client_id)
    cfg = _parse_simple_yaml(path.read_text(encoding="utf-8"))
    cfg["config_path"] = str(path)
    return cfg


def list_clients() -> list[str]:
    return sorted(p.stem for p in CLIENTS_DIR.glob("*.yaml"))
