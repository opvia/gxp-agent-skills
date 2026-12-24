"""Print or compare current trace rows for the bundled fictional demo only."""

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

VENDOR = Path(__file__).resolve().parents[1] / "assets" / "vendor"
HEADER = "serial,client,state,shipment"


def visible(text):
    """Escape line breaks and non-ASCII characters, so no value can pass for another."""
    return text.encode("unicode_escape").decode("ascii")


def load(path, header):
    """Read the rows of a CSV file that has exactly this header."""
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        try:
            lines = [(reader.line_num, row) for row in reader if row]
        except UnicodeDecodeError:
            raise ValueError(f"{path} is not UTF-8 text. Save it as CSV UTF-8") from None
        except csv.Error as error:
            raise ValueError(f"{path} is not valid CSV at line {reader.line_num}: {error}") from None
    if not lines:
        raise ValueError(f"{path} is empty. Start it with {header}")
    (_, found), *lines = lines
    if found != header.split(","):
        raise ValueError(f"{path} starts with {visible(','.join(found))}. Start it with {header}")
    for number, row in lines:
        if len(row) != len(found):
            raise ValueError(f"{path} has {len(row)} fields at line {number}. Use {len(found)}")
    return [tuple(row) for _, row in lines]


def expected(lot, scope):
    installed = {}
    events = load(VENDOR / "events.csv", "serial,sequence,event,connector_lot,nonconformance")
    for serial, _, event, connector_lot, _ in sorted(events, key=lambda row: int(row[1])):
        if event == "Install":
            installed[serial] = connector_lot
        else:
            del installed[serial]
    shipments = {serial: shipment for shipment, serial in load(VENDOR / "shipments.csv", "shipment,serial")}
    for serial, client, _, state in load(VENDOR / "devices.csv", "serial,client,work_order,state"):
        if installed.get(serial) == lot and scope in ("All", client):
            yield serial, client, state, shipments.get(serial, "")


def compare(rows, observed):
    if observed == rows:
        print(f"Matched {sum(rows.values())} current rows. Check history and access separately.")
        return 0
    missing, unexpected = rows - observed, observed - rows
    writer = csv.writer(sys.stdout, quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writerow(["difference", *HEADER.split(",")])
    for label, difference in (("missing", missing), ("unexpected", unexpected)):
        for row in difference.elements():
            writer.writerow([label, *map(visible, row)])
    counts = f"{sum(missing.values())} missing, {sum(unexpected.values())} unexpected"
    print(f"Mismatch: {counts}.", file=sys.stderr)
    return 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lot", choices=["CL-041", "CL-014"])
    parser.add_argument("scope", choices=["All", "North"])
    parser.add_argument("--check", type=Path, help="Observed synthetic rows in CSV format")
    args = parser.parse_args()
    try:
        rows = Counter(expected(args.lot, args.scope))
        observed = Counter(load(args.check, HEADER)) if args.check else None
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.check:
        return compare(rows, observed)
    print(HEADER)
    csv.writer(sys.stdout, lineterminator="\n").writerows(rows.elements())
    return 0


if __name__ == "__main__":
    sys.exit(main())
