# Repository context

This repository collects diverse models with set-packing and set-partitioning
structure for experiments to improve solvers. Models in `instances/` are
stored as compressed MPS files. The separately labeled supplemental RMP models have
empty rows of the form `0 <= 1`, which the strict raw-row classifier counts as
other rows. Their nonempty rows have positive-unit packing/partitioning form;
original `rmp23`-`rmp25` continuous columns are now explicitly binary, without
changing their feasible integer sets. See `README.md` and `CHARACTERISTICS.md`
for the recorded classifications and cohorts.

Maintain a best-known feasible objective for each instance where available,
preferably a proven optimum: these references can support primal-integral
comparisons. `bks.tsv` records objective, sense, source, and proof status;
do not treat `best_known` as an optimality proof. Some corresponding feasible
vectors are provided in `solutions/`. Primal integral and the primal-dual
integral (PDI) used in the existing CBC study are distinct metrics.

## Build and test

Build the dependency stack from the CBC/COIN workspace using:

```sh
cbc-workspace config --opt --no-nauty --install
```

The C++ tools require the installed CBC and OSI/CLP development packages.
After adding the installation to `PKG_CONFIG_PATH`, compile them with:

```sh
c++ -std=c++17 tools/extract_features.cpp \
  -o tools/extract_features $(pkg-config --cflags --libs cbc osi-clp)
c++ -std=c++17 tools/cbc_validate_sol.cpp \
  -o tools/cbc_validate_sol $(pkg-config --cflags --libs cbc osi-clp)
```

Python reporting/curation uses only the scripts under `tools/`; reporting
requires NumPy and matplotlib. Run the focused unittest suite from the
repository root:

```sh
PYTHONPATH=tools python3 -m unittest tools/test_study.py
```

Run one test class method directly with:

```sh
PYTHONPATH=tools python3 -m unittest \
  tools.test_study.StudyTest.test_cumulative_plot_matches_exact_integral
```

Other useful focused tests include
`test_missing_and_out_of_order_final_events_fail` and
`test_late_proof_does_not_count_as_within_horizon`.

Generate and inspect CLI usage rather than assuming flags:

```sh
python3 tools/curate.py --help
python3 tools/run_study.py --help
python3 tools/report.py --help
python3 tools/confirmation_pdf.py --help
```

A smoke study can be prepared and run without invoking the complete benchmark:

```sh
python3 tools/run_study.py run --out /tmp/spp-smoke \
  --cbc /path/to/cbc --validator /path/to/cbc_validate_sol \
  --instances air03 --sec 30 --jobs 1 --seeds 6401 --no-controls
```

`prepare` creates a frozen task manifest; `run` executes all tasks through GNU
`parallel`, validates solutions, and calls `report.py`. Use `resume` to
continue an existing manifest; never edit an existing manifest or mix old runs
into a new study.

The final confirmation PDF can be regenerated with:

```sh
python3 tools/confirmation_pdf.py --evidence /path/to/evidence --out /tmp/report
cd /tmp/report
pandoc UPDATED-REPORT.md --pdf-engine=xelatex \
  -V mainfont='DejaVu Sans' -V monofont='DejaVu Sans Mono' \
  -o sppgrasp-auto-confirmation.pdf
```

No repository-wide linter or Make/CMake build is present.

## Architecture

- `instances/*.mps.gz` is the versioned model collection.
- `instances.tsv` is the selected-model catalog; `bks.tsv` is the reference
  objective/status catalog. Both are TSVs and must remain aligned.
- `metadata/all-features.tsv` stores the fresh OsiFeatures extraction,
  `metadata/selection.json` records selection rules, and
  `CHARACTERISTICS.md` is the derived human-readable table.
- `tools/curate.py` combines fresh CBC/Osi features with raw-row structural
  checks and rewrites the catalog and reference tables.
- `tools/extract_features.cpp` reads one MPS and reports OsiFeatures plus exact
  packing/partitioning/native-SppGrasp eligibility fields.
- `tools/cbc_validate_sol.cpp` independently checks CBC solution vectors:
  bounds, integrality, row feasibility, recomputed objective, and expected
  BKS status/objective.
- `tools/cbc_pdi.py` contains the vendored PDI trace implementation.
  `tools/UPSTREAM.md` records its provenance.
- `tools/run_study.py` creates immutable experiment manifests, dispatches CBC
  solves with GNU `parallel`, validates every run, and preserves raw logs,
  progress CSVs, solutions, and JSON records.
- `tools/report.py` is evidence-gated: it writes `INCOMPLETE` unless every
  planned run is present and valid. It computes PDI, terminal gaps, paired
  instance deltas, and instance-bootstrap confidence intervals.
- `tools/confirmation_pdf.py` verifies archived full-study evidence and
  reproducibly regenerates the printable report and figures.
- `results/<study>/` is archival evidence, not generated scratch output.
  Preserve manifests, patches, raw artifacts, reports, and source provenance.

## Repository conventions

- SHA-256 checksums in `instances.tsv` must match every file in `instances/`.
  The study launcher rejects mismatches.
- Preserve model provenance; when a model changes, update its checksum and
  derived metadata and distinguish historical results from the new version.
- PDI is the primary metric in the documented CBC study and uses the complete
  progress CSV clock.
  A proof closes the gap at its actual event timestamp; interrupted runs hold
  the last gap through the horizon. A missing incumbent is reported explicitly
  and is not converted into a conventional finite MIP gap.
- Progress CSV validation requires finite, ordered timestamps and a positive
  final `final` event. Approximate log timestamps are not acceptable fallbacks
  for PDI in the experimental harness.
- Run-level validation is evidence-gating, not optional reporting. Exclude
  missing or failed runs only through explicit incomplete reporting; never
  silently omit them from averages.
- Aggregate outcomes are primary only for complete, validated studies. Paired
  summaries compare matched seeds; bootstrap differences by instance, not seed.
- Preserve separate cohorts and studies: do not merge preliminary, failed,
  repaired, or alternate-round runs with a frozen confirmation.
- CBC experiments freeze binaries and runtime libraries, pin source revisions
  and build flags, verify input hashes, and cap wall time outside solver time.
  Thread configuration and random seeds belong in the manifest and commands,
  not in reporting-only post-processing.
- CBC per-run environment uses one BLAS/OpenMP thread:
  `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, and
  `BLIS_NUM_THREADS=1`.
