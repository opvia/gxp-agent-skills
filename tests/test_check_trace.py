"""Checks that check_trace.py never passes a wrong export, and says why it refuses one."""

import csv
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SKILL = Path(__file__).resolve().parents[1] / "skills/edhr-software-demo"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SKILL / "scripts"))

import check_trace  # noqa: E402

PACK = SKILL / "assets/vendor"
EXPORT = """serial,client,state,shipment
D-401,North,Shipped,S-301
D-404,North,Held,
"""
MATCHED = "Matched 2 current rows. Check history and access separately.\n"


def run(*arguments):
    """Run the checker on an ASCII-only terminal. Return its exit code, output and errors."""
    output, errors = io.TextIOWrapper(io.BytesIO(), encoding="ascii"), io.StringIO()
    with mock.patch.multiple(sys, argv=["check_trace.py", *arguments], stdout=output, stderr=errors):
        try:
            code = check_trace.main()
        except SystemExit as stop:
            code = stop.code
    output.flush()
    return code, output.buffer.getvalue().decode("ascii"), errors.getvalue()


class SkillTest(unittest.TestCase):
    def test_key_agrees_with_the_private_table(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for lot in ("CL-041", "CL-014"):
            shipped, held, stock = re.search(rf"^\| {lot} \|(.*?)\|(.*?)\|(.*?)\|", skill, re.M).groups()
            table = {(serial, "Shipped", shipment) for serial, shipment in re.findall(r"(D-\d+) \((S-\d+)\)", shipped)}
            table |= {(serial, "Held", "") for serial in re.findall(r"D-\d+", held)}
            table |= {(serial, "In stock", "") for serial in re.findall(r"D-\d+", stock)}
            table = sorted((serial, "North" if serial <= "D-404" else "West", *rest) for serial, *rest in table)
            for scope in ("All", "North"):
                with self.subTest(lot=lot, scope=scope):
                    _, *rows = csv.reader(io.StringIO(run(lot, scope)[1]))
                    self.assertEqual(
                        sorted(map(tuple, rows)), [row for row in table if scope in ("All", row[1])]
                    )

    def test_supplier_pack_holds_no_answers(self):
        names = ["README.txt", "actions.csv", "devices.csv", "events.csv", "nonconformances.csv", "shipments.csv"]
        self.assertEqual(sorted(path.name for path in PACK.glob("[!.]*")), names)
        self.assertNotRegex((PACK / "README.txt").read_text(encoding="utf-8"), r"\b(D|S|NC|CA)-\d")

    def test_printed_key_passes_its_own_check(self):
        command = [sys.executable, "scripts/check_trace.py", "CL-041", "North"]
        with tempfile.TemporaryDirectory() as folder:
            key = Path(folder) / "key.csv"
            key.write_bytes(subprocess.run(command, cwd=SKILL, stdout=subprocess.PIPE, check=True).stdout)
            self.assertEqual(key.read_text(encoding="utf-8"), EXPORT)
            subprocess.run([*command, "--check", key], cwd=SKILL, stdout=subprocess.PIPE, check=True)


class CheckTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "observed.csv"

    def check(self, export):
        self.path.write_bytes(export if isinstance(export, bytes) else export.encode("utf-8"))
        return run("CL-041", "North", "--check", str(self.path))

    def assert_mismatch(self, export, *differences):
        code, output, errors = self.check(export)
        self.assertEqual(output.splitlines()[1:], list(differences))
        missing = sum(line.startswith('"missing"') for line in differences)
        self.assertEqual(errors, f"Mismatch: {missing} missing, {len(differences) - missing} unexpected.\n")
        self.assertEqual(code, 1)

    def assert_refused(self, export, message):
        code, output, errors = self.check(export)
        self.assertEqual((code, output), (2, ""))
        self.assertIn(f"error: {self.path} {message}\n", errors)

    def test_order_and_csv_dialect_do_not_matter(self):
        header, shipped, held = EXPORT.splitlines(keepends=True)
        for name, export in {
            "same": EXPORT,
            "reordered": header + held + shipped,
            "quoted": '"serial","client","state","shipment"\n"D-401","North","Shipped","S-301"\n"D-404","North","Held",""\n',
            "byte order mark": "\ufeff" + EXPORT,
            "Windows line ends": EXPORT.replace("\n", "\r\n"),
            "no final line end": EXPORT.rstrip("\n"),
            "blank last line": EXPORT + "\n",
            "blank line": header + shipped + "\n" + held,
        }.items():
            with self.subTest(name):
                self.assertEqual(self.check(export), (0, MATCHED, ""))

    def test_missing_and_extra_rows_fail(self):
        shipped, held = '"D-401","North","Shipped","S-301"', '"D-404","North","Held",""'
        header, first, _ = EXPORT.splitlines(keepends=True)
        self.assert_mismatch(header, f'"missing",{shipped}', f'"missing",{held}')
        self.assert_mismatch(header + first, f'"missing",{held}')
        self.assert_mismatch(EXPORT + first, f'"unexpected",{shipped}')
        # Another client's record, the same record under a false name, and one left blank.
        self.assert_mismatch(EXPORT + "D-406,West,In stock,\n", '"unexpected","D-406","West","In stock",""')
        self.assert_mismatch(EXPORT + "D-406,North,In stock,\n", '"unexpected","D-406","North","In stock",""')
        self.assert_mismatch(EXPORT + ",,,\n", '"unexpected","","","",""')

    def test_changed_value_fails_and_shows_the_difference(self):
        for old, new, shown in (
            ("S-301", "S-302", "S-302"),
            ("Shipped", "shipped", "shipped"),
            ("Shipped", "Shipped ", "Shipped "),
            ("Shipped", " Shipped", " Shipped"),
            ("Shipped", '"Shipped\n"', r"Shipped\n"),
            ("D-401", "D-4O1", "D-4O1"),
            ("D-401", "D\u2011401", r"D\u2011401"),
            ("D-401", "D-401\xa0", r"D-401\xa0"),
            ("D-401", "D-401\u200b", r"D-401\u200b"),
            ("S-301", "\u0405-301", r"\u0405-301"),
        ):
            with self.subTest(shown):
                row = '"D-401","North","Shipped","S-301"'
                self.assert_mismatch(
                    EXPORT.replace(old, new), f'"missing",{row}', f'"unexpected",{row.replace(old, shown)}'
                )

    def test_value_cannot_print_a_line_of_its_own(self):
        for start in ("\n", "\r", "\x1b[2J", "\x85"):
            with self.subTest(repr(start)):
                code, output, _ = self.check(f'{EXPORT}"{start}{MATCHED}",North,Held,\n')
                self.assertEqual(code, 1)
                self.assertEqual([line[:12] for line in output.splitlines()], ['"difference"', '"unexpected"'])
                self.assertNotRegex(output, r"[^\n -~]")

    def test_unusable_export_says_what_to_change(self):
        start = "Start it with serial,client,state,shipment"
        self.assert_refused("", f"is empty. {start}")
        self.assert_refused("\n\n", f"is empty. {start}")
        for first in (
            "D-401,North,Shipped,S-301",
            "serial,client,state",
            "serial,client,state,shipment,lot",
            "client,serial,state,shipment",
            "Serial,Client,State,Shipment",
            "serial;client;state;shipment",
        ):
            self.assert_refused(f"{first}\nD-401,North,Shipped,S-301\n", f"starts with {first}. {start}")
        self.assert_refused(EXPORT + "D-406,North,In stock\n", "has 3 fields at line 4. Use 4")
        self.assert_refused(EXPORT + "D-406,North,In stock,,\n", "has 5 fields at line 4. Use 4")
        self.assert_refused(EXPORT + '"D-406,North\n', "is not valid CSV at line 4: unexpected end of data")
        for export in (EXPORT.encode("utf-16"), EXPORT.replace("-", "\u2013").encode("cp1252")):
            self.assert_refused(export, "is not UTF-8 text. Save it as CSV UTF-8")

    def test_missing_file_is_named(self):
        code, output, errors = run("CL-041", "North", "--check", str(self.path))
        self.assertEqual((code, output), (2, ""))
        self.assertIn(f"No such file or directory: '{self.path}'", errors)

    def test_supplier_pack_saved_again_by_a_spreadsheet(self):
        pack = self.path.parent
        with mock.patch.object(check_trace, "VENDOR", pack):
            for path in PACK.glob("*.csv"):
                (pack / path.name).write_bytes(b"\xef\xbb\xbf" + path.read_bytes().replace(b"\n", b"\r\n"))
            self.assertEqual(run("CL-041", "North"), (0, EXPORT, ""))
            (pack / "events.csv").write_bytes((PACK / "events.csv").read_bytes().replace(b'"', b"").replace(b",", b";"))
            code, output, errors = run("CL-041", "North")
            self.assertEqual((code, output), (2, ""))
            self.assertIn(f"{pack / 'events.csv'} starts with serial;sequence;", errors)


if __name__ == "__main__":
    unittest.main()
