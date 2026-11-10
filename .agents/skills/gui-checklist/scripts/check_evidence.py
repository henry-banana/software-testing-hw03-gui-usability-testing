"""Check design IDs and execution evidence without modifying input files."""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


GUI_ROW = re.compile(r"^\|\s*(GUI-[A-Z0-9][A-Z0-9-]*)\s*\|\s*[^|]+\|\s*([^|]+)\|")
STATUSES = ("Passed", "Failed", "Blocked")
RUN_FIELDS = ("platform", "browser", "version", "os", "webUrl", "baseline")


def design_cases(path):
    in_table = False
    cases = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.strip() == "## Checklist":
            in_table = True
            continue
        if in_table and line.startswith(("# ", "## ")):
            break
        match = GUI_ROW.match(line) if in_table else None
        if match:
            case_id, screen = match.groups()
            if case_id in cases:
                raise ValueError(f"{path}: duplicate checklist ID {case_id}")
            cases[case_id] = screen.strip()
    if not cases:
        raise ValueError(f"{path}: no GUI rows under ## Checklist")
    return cases


def load_run(path, cases):
    run = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(run, dict):
        raise ValueError(f"{path}: expected a JSON object")
    missing = [field for field in RUN_FIELDS if not isinstance(run.get(field), str) or not run[field].strip()]
    if missing:
        raise ValueError(f"{path}: missing run metadata {', '.join(missing)}")
    if not isinstance(run.get("results"), list):
        raise ValueError(f"{path}: results must be a list")
    rows = {}
    for row in run["results"]:
        case_id = row.get("id") if isinstance(row, dict) else None
        if not isinstance(case_id, str) or case_id not in cases:
            raise ValueError(f"{path}: result outside checklist: {case_id!r}")
        if case_id in rows:
            raise ValueError(f"{path}: duplicate result for {case_id}")
        rows[case_id] = row
    return run, rows


def check_row(row, root, platform):
    case = f"{platform}/{row['id']}"
    status = row.get("status")
    if status not in STATUSES:
        raise ValueError(f"{case}: unsupported verdict {status!r}")
    if status == "Blocked":
        raise ValueError(f"{case}: Blocked, resolve the fixture or environment and rerun")
    if "actual" not in row:
        raise ValueError(f"{case}: missing actual")
    if status == "Failed":
        reference = row.get("screenshot")
        if not isinstance(reference, str) or not reference.strip():
            raise ValueError(f"{case}: missing failure image")
        image = (root / reference).resolve()
        if not image.is_relative_to(root) or not image.is_file() or image.stat().st_size == 0:
            raise ValueError(f"{case}: missing, empty or out-of-root failure image: {reference}")


def verify(args):
    cases = design_cases(args.checklist)
    selected = [case for case, screen in cases.items() if not args.screen or screen.casefold() == args.screen.casefold()]
    if len(selected) < args.min_items:
        raise ValueError(f"selected {len(selected)} items, require at least {args.min_items}")

    root = args.root.resolve()
    verdicts = {}
    baseline = None
    for path in args.logs:
        run, rows = load_run(path, cases)
        platform = run["platform"]
        if platform in verdicts:
            raise ValueError(f"duplicate platform {platform}")
        if baseline is not None and run["baseline"] != baseline:
            raise ValueError(f"{platform}: SUT baseline differs from earlier log")
        baseline = run["baseline"]
        absent = [case for case in selected if case not in rows]
        if absent:
            raise ValueError(f"{platform}: missing results for {', '.join(absent)}")
        for case in selected:
            check_row(rows[case], root, platform)
        verdicts[platform] = {case: rows[case]["status"] for case in selected}

    if len(verdicts) < args.min_platforms:
        raise ValueError(f"verified {len(verdicts)} platforms, require at least {args.min_platforms}")
    print(f"{args.screen or 'All screens'}: {len(selected)} items, {len(verdicts)} platforms")
    for platform, rows in verdicts.items():
        count = Counter(rows.values())
        print(f"{platform}: {count['Passed']} Passed, {count['Failed']} Failed, 0 Blocked")
    differences = [case for case in selected if len({rows[case] for rows in verdicts.values()}) > 1]
    if differences:
        print(f"Verdict differences: {', '.join(differences)}")
    print(f"Verified {len(selected) * len(verdicts)} results and all referenced failure images.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checklist", type=Path)
    parser.add_argument("logs", type=Path, nargs="+")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="base directory for image paths")
    parser.add_argument("--screen", help="verify all checklist rows for one screen")
    parser.add_argument("--min-items", type=int, default=1)
    parser.add_argument("--min-platforms", type=int, default=1)
    args = parser.parse_args()
    if args.min_items < 1 or args.min_platforms < 1:
        parser.error("minimum item and platform counts must be positive")
    try:
        verify(args)
    except (OSError, ValueError) as error:
        print(f"Evidence check failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
