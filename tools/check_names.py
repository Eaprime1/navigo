#!/usr/bin/env python3
"""Check registry/navigo-names.yaml.

Errors (exit 1): missing fields, unknown status or scheme, duplicate names,
a settled pattern name that does not match the pattern.
Notes (exit 0): fits_pattern values that disagree with the pattern check.

Usage: python3 tools/check_names.py [path]
"""
import re
import sys

import yaml

STATUSES = {"settled", "proposed", "unconfirmed", "idea", "lore", "shadow", "retired"}
SCHEMES = {"pattern", "numbered", "key", "label", "alias"}
FITS = {"yes", "no", "n/a"}
REQUIRED = ("name", "scheme", "who", "status", "fits_pattern", "source")
# navigo_<model> or navigo_<platform>-<model>; lower case letters and digits only
PATTERN = re.compile(r"^navigo_[a-z0-9]+(-[a-z0-9]+)?$")


def main(path):
    with open(path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    errors, notes, seen = [], [], set()
    for i, row in enumerate(data.get("names", []), start=1):
        label = row.get("name", f"row {i}")
        for field in REQUIRED:
            if field not in row or row[field] in (None, ""):
                errors.append(f"{label}: missing {field}")
        if row.get("status") not in STATUSES:
            errors.append(f"{label}: unknown status {row.get('status')!r}")
        if row.get("scheme") not in SCHEMES:
            errors.append(f"{label}: unknown scheme {row.get('scheme')!r}")
        fits = str(row.get("fits_pattern"))
        if fits not in FITS:
            errors.append(f"{label}: fits_pattern must be yes, no or n/a")
        key = str(label).lower()
        if key in seen:
            errors.append(f"{label}: duplicate name")
        seen.add(key)
        if row.get("scheme") == "pattern" and row.get("status") not in ("lore",):
            matches = bool(PATTERN.match(str(label)))
            if row.get("status") == "settled" and not matches:
                errors.append(f"{label}: settled but does not match the pattern")
            if fits == "yes" and not matches:
                notes.append(f"{label}: marked fits_pattern yes but fails the shape check")
    counts = {}
    for row in data.get("names", []):
        counts[row.get("status")] = counts.get(row.get("status"), 0) + 1
    print("names by status: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    for n in notes:
        print("note: " + n)
    for e in errors:
        print("error: " + e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "registry/navigo-names.yaml"))
