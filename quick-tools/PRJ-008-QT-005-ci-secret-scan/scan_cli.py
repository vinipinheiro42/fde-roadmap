from pathlib import Path

from scan import scan

if __name__ == "__main__":
    hits = scan(Path(__file__).resolve().parents[2])
    if hits:
        raise SystemExit("secret patterns: " + ", ".join(hits))
    print("scan_ok")
