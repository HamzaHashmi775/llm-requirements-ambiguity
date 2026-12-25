"""Validate task-map coverage and approved 19-task HumanEval expansion.

Usage:
  python src/validate_study.py [--subset heval|bcb]
"""

from collections import Counter
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    subset = "heval"
    if "--subset" in sys.argv:
        i = sys.argv.index("--subset")
        if i + 1 >= len(sys.argv):
            raise SystemExit("missing --subset value")
        subset = sys.argv[i + 1]

    base = ROOT / "data" if subset == "heval" else ROOT / "data" / "bcb"
    task_map = json.loads((base / "task_map.json").read_text(encoding="utf-8"))

    if subset == "heval" and len(task_map) != 19:
        raise SystemExit(f"expected 19 HumanEval requirements, found {len(task_map)}")

    ids = [t["id"] for t in task_map]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate requirement IDs")

    pairs = [tuple(t["pair"]) for t in task_map]
    allowed = {tuple(sorted(p)) for p in (
        ("L", "M"), ("L", "S"), ("L", "V"), ("S", "M"), ("S", "V"), ("M", "V")
    )}
    invalid = [p for p in pairs if tuple(sorted(p)) not in allowed]
    if invalid:
        raise SystemExit(f"invalid ambiguity pairs: {invalid}")

    pair_counts = Counter("+".join(p) for p in pairs)
    type_counts = Counter(t for p in pairs for t in p)

    print(f"{subset}: {len(task_map)} requirements")
    print("pair_counts:", dict(sorted(pair_counts.items())))
    print("type_counts:", dict(sorted(type_counts.items())))

    if subset == "heval":
        expected_pairs = {"L+M": 4, "L+S": 3, "L+V": 2, "S+M": 3, "S+V": 4, "M+V": 3}
        actual_pairs = {key: pair_counts[key] for key in expected_pairs}
        if actual_pairs != expected_pairs:
            raise SystemExit(f"HumanEval pair coverage mismatch: {actual_pairs}")
        if type_counts != Counter({"L": 9, "S": 10, "M": 10, "V": 9}):
            raise SystemExit(f"HumanEval type coverage mismatch: {type_counts}")

    approved = base / "combined"
    if approved.exists():
        pending = [
            p.stem for p in sorted(approved.glob("*.json"))
            if json.loads(p.read_text(encoding="utf-8")).get("status") != "approved"
        ]
        print("combined_status:", "none pending" if not pending else f"pending {pending}")

    print("validation passed")


if __name__ == "__main__":
    main()
