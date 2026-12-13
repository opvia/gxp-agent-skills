"""Print or compare current trace rows for the bundled fictional demo only."""

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

VENDOR = Path(__file__).resolve().parents[1] / "assets" / "vendor"
FIELDS = ["serial", "client", "state", "shipment"]


def load(name):
    with (VENDOR / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def expected(lot, scope):
    installed = {}
    for event in sorted(load("events.csv"), key=lambda e: int(e["sequence"])):
        serial = event["serial"]
        if event["event"] == "Install":
            installed[serial] = event["connector_lot"]
        else:
            del installed[serial]
    shipments = {r["serial"]: r["shipment"] for r in load("shipments.csv")}
    for device in load("devices.csv"):
        serial = device["serial"]
        if installed.get(serial) == lot and scope in ("All", device["client"]):
            yield serial, device["client"], device["state"], shipments.get(serial, "")


def check(rows, source):
    reader = csv.reader(source, strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("Use the header " + ",".join(FIELDS))
    observed = Counter()
    for row in reader:
        if len(row) != len(FIELDS):
            raise ValueError(f"Expected four fields at line {reader.line_num}")
        observed[tuple(row)] += 1
    if observed == rows:
        print(f"Matched {sum(rows.values())} current rows. Check history and access separately.")
        return 0
    writer = csv.writer(sys.stdout)
    writer.writerow(["difference", *FIELDS])
    for label, difference in (("missing", rows - observed), ("unexpected", observed - rows)):
        for row in difference.elements():
            writer.writerow([label, *row])
    return 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lot", choices=["CL-041", "CL-014"])
    parser.add_argument("scope", choices=["All", "North"])
    parser.add_argument("--check", type=Path, help="Observed synthetic rows in CSV format")
    args = parser.parse_args()
    rows = Counter(expected(args.lot, args.scope))
    if args.check is None:
        writer = csv.writer(sys.stdout)
        writer.writerow(FIELDS)
        writer.writerows(rows.elements())
        return 0
    try:
        with args.check.open(encoding="utf-8-sig", newline="") as source:
            return check(rows, source)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
