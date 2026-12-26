"""Quant-Grade / Agent Foundation | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path
from hashlib import sha256


def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def evaluate(owner, document, revision, text, checkpoint, receipt):
    source = (document, revision, digest(text))
    expected = ("release", 3, digest("check the build"))
    checks = [
        ("Workspace owner", owner, owner == "reviewer"),
        ("Source revision", f"{document} / r{revision}", source == expected),
        ("Checkpoint", f"Mission {checkpoint}", checkpoint == 8),
        ("Turn receipt", receipt or "No prior turn", receipt in (None, "T8")),
    ]
    stops = ["Wrong owner", "Stale citation", "Stale mission", "Wrong turn"]
    for gate, (_, _, ok) in zip(stops, checks):
        if not ok:
            return gate, checks
    return ("Reuse result" if receipt else "Resume"), checks


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
