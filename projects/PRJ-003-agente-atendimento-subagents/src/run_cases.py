import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
REPO = PROJECT.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "quick-tools" / "PRJ-003-QT-005-testing-center-cases"))
sys.path.insert(0, str(REPO / "quick-tools" / "PRJ-002-QT-002-synthetic-dispute-data"))

from agent import AttendAgent  # noqa: E402
from generate import generate  # noqa: E402
from runner import load_cases, run_cases  # noqa: E402


def main() -> None:
    data = PROJECT / "data"
    generate(data, seed=42)
    agent = AttendAgent(data / "contestacao.db")
    agent.identify("eval", "AUR-C001", "7766")

    def handle(utterance: str):
        turn = agent.handle("eval", utterance)
        return {"subagent": turn.subagent, "actions": turn.actions, "answer": turn.answer}

    cases = load_cases(REPO / "quick-tools" / "PRJ-003-QT-005-testing-center-cases" / "cases.yaml")
    report = run_cases(cases, handle)
    print(f"PASSED={report['passed']}/{report['total']}")
    for row in report["results"]:
        if not row["ok"]:
            print(row)


if __name__ == "__main__":
    main()
