import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "quick-tools"
sys.path.insert(0, str(ROOT / "PRJ-006-QT-005-pipeline-orchestrator"))
sys.path.insert(0, str(ROOT / "PRJ-006-QT-003-unified-profile"))
sys.path.insert(0, str(ROOT / "PRJ-006-QT-006-warehouse-adapter"))

from orchestrator import run  # noqa: E402
from profile import agent_view  # noqa: E402
from warehouse import count_profiles, load_profiles  # noqa: E402


def demo(role: str = "attendant") -> dict:
    result = run("federated")
    marina = next(p for p in result["profiles"] if p["phone"] == "11988881001")
    conn = load_profiles(result["profiles"])
    return {
        "profiles": count_profiles(conn),
        "view": agent_view(marina, role),
        "quality": result["quality"],
    }
