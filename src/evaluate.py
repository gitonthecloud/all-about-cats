"""
Run the test questions against the real model.
Usage: python evaluate.py [--limit N] [--delay SECONDS]
where --limit evaluates up to N test cases
      --delay is idle time between each test
"""
import argparse
import json
import sys
import time
from pathlib import Path

from qa import ask


def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int)
    parser.add_argument("--delay", type=float, default=5)
    args = parser.parse_args()

    # Get the project root directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Construct the JSON file path
    json_path = BASE_DIR / "data" / "cases.json"

    # Read the JSON file
    with open(json_path, encoding="utf-8") as f:
        cases = json.load(f)[: args.limit]

    passed = 0
    for case in cases:
        try:
            r = ask(case["question"])
            problems = []
            if not any(word.lower() in r["answer"].lower() for word in case["expect_any"]):
                problems.append(f"answer lacks any of {case['expect_any']}: {r['answer'][:150]!r}")
            if case["uses_tool"] is not None and bool(r["tools"]) != case["uses_tool"]:
                problems.append(f"tools called: {r['tools']}")
        except Exception as exc:
            problems = [f"{type(exc).__name__}: {exc}"]
        passed += not problems
        print("PASS" if not problems else "FAIL", case["name"], "; ".join(problems))
        time.sleep(args.delay)

    print(f"{passed}/{len(cases)} passed")
    sys.exit(0 if passed == len(cases) else 1)


if __name__ == '__main__':
    run()
