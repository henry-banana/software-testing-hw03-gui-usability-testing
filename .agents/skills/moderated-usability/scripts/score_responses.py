"""Score complete SUS or UEQ-S CSV responses without changing the source."""

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean


COLUMNS = ("session_id", "scale", "item_id", "response")
INSTRUMENTS = {"SUS": (10, 5), "UEQ-S": (8, 7)}


def read_responses(path):
    sessions = defaultdict(dict)
    scale = None
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise ValueError(f"expected CSV columns: {', '.join(COLUMNS)}")
        for row in reader:
            line = f"line {reader.line_num}"
            if None in row or any(value is None or not value.strip() for value in row.values()):
                raise ValueError(f"{line}: expected four nonempty fields")
            session, instrument, item_text, response_text = (row[field].strip() for field in COLUMNS)
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,31}", session):
                raise ValueError(f"{line}: use a pseudonymous session code")
            instrument = instrument.upper()
            if instrument not in INSTRUMENTS:
                raise ValueError(f"{line}: scale must be SUS or UEQ-S")
            if scale is not None and instrument != scale:
                raise ValueError(f"{line}: use one scale per analysis")
            scale = instrument
            item_count, maximum = INSTRUMENTS[scale]
            match = re.fullmatch(r"Q?([0-9]{1,2})", item_text, flags=re.IGNORECASE)
            item = int(match[1]) if match else 0
            if not 1 <= item <= item_count:
                raise ValueError(f"{line}: item_id outside {scale} range 1 to {item_count}")
            if not re.fullmatch(r"[1-7]", response_text) or int(response_text) > maximum:
                raise ValueError(f"{line}: response must be an integer from 1 to {maximum}")
            if item in sessions[session]:
                raise ValueError(f"{line}: duplicate item {item} for {session}")
            sessions[session][item] = int(response_text)

    if not sessions:
        raise ValueError("no responses to score")
    required = set(range(1, INSTRUMENTS[scale][0] + 1))
    for session, responses in sessions.items():
        if missing := sorted(required - responses.keys()):
            raise ValueError(f"{session}: missing items {', '.join(map(str, missing))}")
    return scale, sessions


def score(scale, responses):
    if scale == "SUS":
        total = sum(value - 1 if item % 2 else 5 - value for item, value in responses.items())
        return {"sus": 2.5 * total}
    return {
        "pragmatic": mean(responses[item] - 4 for item in range(1, 5)),
        "hedonic": mean(responses[item] - 4 for item in range(5, 9)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", type=Path)
    parser.add_argument("--expected-sessions", type=int, help="required number of complete sessions")
    args = parser.parse_args()
    if args.expected_sessions is not None and args.expected_sessions < 1:
        parser.error("expected session count must be positive")
    try:
        scale, sessions = read_responses(args.responses)
        if args.expected_sessions is not None and len(sessions) != args.expected_sessions:
            raise ValueError(f"expected {args.expected_sessions} complete sessions, found {len(sessions)}")
        per_session = {session: score(scale, responses) for session, responses in sorted(sessions.items())}
        metrics = ("sus",) if scale == "SUS" else ("pragmatic", "hedonic")
        summary = {key: round(mean(row[key] for row in per_session.values()), 2) for key in metrics}
        print(json.dumps({"scale": scale, "n": len(sessions), "per_session": per_session, "mean": summary}, indent=2))
    except (OSError, ValueError, csv.Error) as error:
        print(f"Cannot score responses: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
