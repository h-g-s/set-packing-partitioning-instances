#!/usr/bin/env python3
"""Append set covering and SPPC-dominant models to the collection.

Membership and cohorts come from exact raw-row counts written by row_scan
(rows over binary columns with all coefficients +1, or all -1 after sign
normalisation, and right-hand side 1):

* pure-covering: only covering rows (plus empty rows);
* pure: only packing/partitioning rows (plus empty rows);
* pure-mixed: covering and packing/partitioning rows only;
* covering-dominant / mixed-dominant / spp-dominant: at least 90% of nonempty
  rows are set rows, the rest are other rows; covering rows are at least 50%
  of the set rows, at least 5%, or below 5%, respectively;
* assignment-capacity: generalised assignment models (partitioning rows plus
  capacity knapsacks) from the OR-Library a/c/d/e families;
* supplemental: RMP application models.

Models are copied unchanged; negated rows are only normalised for counting.
"""

# SPDX-License-Identifier: EPL-2.0
import argparse
import csv
import hashlib
import re
import shutil
from pathlib import Path

GAP = re.compile(r"^[acde]\d+$")
MIN_SET_SHARE = 0.9


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def cohort(name, part, pack, cov, other, nonempty):
    sets = part + pack + cov
    if sets < MIN_SET_SHARE * nonempty or sets == 0:
        return None
    if name.startswith("rmp"):
        return "supplemental"
    if other == 0:
        if cov == 0:
            return "pure"
        return "pure-covering" if part + pack == 0 else "pure-mixed"
    if GAP.match(name):
        return "assignment-capacity"
    if cov >= 0.5 * sets:
        return "covering-dominant"
    return "mixed-dominant" if cov >= 0.05 * sets else "spp-dominant"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scan", type=Path, required=True, help="row_scan output")
    ap.add_argument("--references", type=Path, required=True,
                    help="TSV: instance status objective source")
    ap.add_argument("--miplib2017", type=Path, required=True,
                    help="names in the MIPLIB 2017 collection")
    ap.add_argument("--miplib3", type=Path, required=True,
                    help="names in MIPLIB 3")
    ap.add_argument("--exclude", type=Path, required=True,
                    help="TSV: instance reason")
    a = ap.parse_args()
    root = Path(__file__).resolve().parents[1]
    miplib = set(a.miplib2017.read_text().split())
    miplib3 = set(a.miplib3.read_text().split())
    with a.references.open() as f:
        refs = {r["instance"]: r for r in csv.DictReader(f, delimiter="\t")}
    with a.exclude.open() as f:
        excluded = {r["instance"]: r["reason"] for r in csv.DictReader(f, delimiter="\t")}
    with (root / "instances.tsv").open() as f:
        reader = csv.DictReader(f, delimiter="\t")
        fields = list(reader.fieldnames)
        current = list(reader)
    with (root / "bks.tsv").open() as f:
        bks_reader = csv.DictReader(f, delimiter="\t")
        bks_fields = list(bks_reader.fieldnames)
        bks = list(bks_reader)
    present = {r["instance"] for r in current}
    if "covering" not in fields:
        fields.insert(fields.index("packing") + 1, "covering")
        for r in current:
            r["covering"] = "0"
    added, additions = [], []
    for line in a.scan.read_text().splitlines():
        t = line.split("\t")
        path = Path(t[0])
        name = path.name.removesuffix(".mps.gz")
        if name in present or name in excluded:
            continue
        rows, cols, nz, part, pack, cov, empty, other, nbin, nint = map(int, t[1:11])
        sense, negated = t[11], int(t[12])
        label = cohort(name, part, pack, cov, other, rows - empty)
        if label is None:
            raise RuntimeError(f"{name} is not SPPC-dominant; list it in --exclude")
        if name not in refs:
            raise RuntimeError(f"no reference entry for {name}")
        dest = root / "instances" / path.name
        shutil.copyfile(path.resolve(), dest)
        if name in miplib:
            origin, url, lic = ("MIPLIB 2017", f"https://miplib.zib.de/instance_details_{name}.html",
                                "Original MIPLIB terms")
        elif name in miplib3:
            origin, url, lic = "MIPLIB 3", "https://miplib.zib.de/miplib3/", "Original MIPLIB terms"
        elif GAP.match(name) or name.startswith("scp"):
            origin = "OR-Library"
            url = "https://people.brunel.ac.uk/~mastjjb/jeb/info.html"
            lic = "Original source terms"
        elif name.startswith("rmp"):
            origin, url, lic = "Collected application", "", "EPL-2.0"
        else:
            origin, url, lic = "Collected benchmark", "", "Original source terms"
        current.append({
            "instance": name, "rows": rows, "columns": cols, "nonzeros": nz,
            "partitioning": part, "packing": pack, "covering": cov,
            "other_rows": other + empty, "cohort": label,
            "native_slack_rows": "", "native_eligible": "", "sense": sense,
            "origin": origin, "source_url": url, "license": lic,
            "sha256": sha256(dest),
        })
        ref = refs[name]
        bks.append({"instance": name, "status": ref["status"],
                    "objective": ref["objective"], "sense": sense,
                    "source": ref["source"]})
        additions.append({"instance": name, "cohort": label, "binary_columns": nbin,
                          "general_integer_columns": nint,
                          "continuous_columns": cols - nbin - nint,
                          "empty_rows": empty, "negated_set_rows": negated})
        added.append(name)
    if not added:
        raise RuntimeError("nothing added")
    # Keep the existing order and append the additions alphabetically.
    n_current, n_bks = len(current) - len(added), len(bks) - len(added)
    current[n_current:] = sorted(current[n_current:], key=lambda r: r["instance"].lower())
    bks[n_bks:] = sorted(bks[n_bks:], key=lambda r: r["instance"].lower())
    for path, flds, table in ((root / "instances.tsv", fields, current),
                              (root / "bks.tsv", bks_fields, bks)):
        with path.open("w") as f:
            w = csv.DictWriter(f, fieldnames=flds, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(table)
    meta = root / "metadata" / "sppc-additions.tsv"
    with meta.open("w") as f:
        w = csv.DictWriter(f, fieldnames=list(additions[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(additions, key=lambda r: r["instance"].lower()))
    with (root / "metadata" / "sppc-exclusions.tsv").open("w") as f:
        f.write("instance\treason\n")
        for k in sorted(excluded):
            f.write(f"{k}\t{excluded[k]}\n")
    print(f"added {len(added)} models; collection has {len(current)}")


if __name__ == "__main__":
    main()
