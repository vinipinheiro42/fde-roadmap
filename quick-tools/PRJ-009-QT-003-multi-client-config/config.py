from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(client_id: str) -> dict:
    text = (HERE / "clients" / f"{client_id}.yaml").read_text(encoding="utf-8")
    data = {}
    for line in text.splitlines():
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip()
    return data
