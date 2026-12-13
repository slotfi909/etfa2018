"""Export the archived MTF-Storm coverage tables as CSV."""

import csv
from pathlib import Path
import re
import sys


ARCHIVE = (
    Path(__file__).resolve().parent
    / "MTF-Storm_python3_v1/MTF-Storm/results/coverage"
)
ROW = re.compile(r"\s*(.+?)\s+(\d+)\s+(\d+)\s+(\d+\.\d+)\s*")


def coverage_rows():
    for report in sorted(ARCHIVE.rglob("coverage_of_fields*.csv")):
        source = report.relative_to(ARCHIVE).as_posix()
        for line in report.read_text(encoding="utf-8").splitlines():
            match = ROW.fullmatch(line)
            if match:
                yield (source, *match.groups())


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(("report", "field", "valid", "invalid", "coverage_percent"))
    writer.writerows(coverage_rows())
