# Set packing, partitioning and covering instances (SPPC collection)

A research collection of binary programs dominated by set packing
(`Σx ≤ 1`), set partitioning (`Σx = 1`) and set covering (`Σx ≥ 1`) rows,
combining **MIPLIB 2017** models, classic benchmark libraries and real
application models collected over the years. It contains **152** models:

| Cohort | Models | Definition |
|---|---:|---|
| `pure` | 36 | only packing/partitioning rows (plus redundant empty rows) |
| `supplemental` | 28 | RMP application models, at least 90% packing/partitioning rows |
| `pure-covering` | 38 | only covering rows |
| `pure-mixed` | 3 | covering and packing/partitioning rows only |
| `spp-dominant` | 20 | at least 90% set rows, under 5% of them covering |
| `mixed-dominant` | 2 | at least 90% set rows, 5–50% of them covering |
| `covering-dominant` | 6 | at least 90% set rows, at least 50% of them covering |
| `assignment-capacity` | 19 | OR-Library generalised assignment: partitioning rows plus capacity knapsacks |

The first 62 models (`pure` and `supplemental`, below) formed the original
SPP-dominant collection; the [SPPC extension](#sppc-extension) added the other
cohorts, `rmp19` and `ponderthis0517-inf`.

The original 62 comprise **35 pure binary set packing/partitioning models** and
**27 separately labeled supplemental application models** (RMP). **Pure SPP** means
all nonempty rows are positive-unit set packing or partitioning rows; redundant
empty rows are allowed. **SPP-dominant** means at least 90% of the original
rows are such packing or partitioning rows. Counts use exact row checks, not
rounded feature percentages. The supplemental RMP cohort is retained
separately even when its models also satisfy the pure SPP structural
definition; they contain only such nonempty rows and redundant empty rows.

See [instance characteristics](CHARACTERISTICS.md) for model dimensions,
nonzeros, row counts and native slack coverage; [instances.tsv](instances.tsv)
provides source attribution, cohort labels and SHA-256 checksums.
[metadata/all-features.tsv](metadata/all-features.tsv) contains
`OsiFeatures` data for 416 models; selected transformed models are represented
as distributed. The original selection was
structural. The six later additions `rmp20`–`rmp25` are SPP-dominant models
on which CBC [recorded a SppGrasp incumbent](metadata/sppgrasp-additions.tsv).
In the original `rmp23`–`rmp25`, some continuous variables were implicitly
binary: each belongs to one equality with binary variables, all coefficients
equal to one and right-hand side one. These variables are now explicitly
binary in the distributed MPS files. The models otherwise remain unchanged;
their integer-feasible sets and LP relaxations are unchanged. The SppGrasp
events and reference-solution runs describe the original versions.

| Instance | Variables made binary | Original compressed MPS SHA-256 |
|---|---:|---|
| rmp23 | 124 | `14353c3f05b0f81ee88441588c4c5c26ab3e3e63e940ccb91955915ea825e45b` |
| rmp24 | 26 | `e7b9be98ab2dd7e7fd2566f06c90b17216d9bcc63d72984ac85be5dcc37a5a01` |
| rmp25 | 13 | `1e68d34cac607c578bd7ae96ce93e10428e5af9329bd9258cef080ae045332d3` |

The unchanged models `rmp_7`, `rmp_8` and `rmp_9` were added as `rmp26`,
`rmp27` and `rmp28`, respectively. They are binary, with only packing,
partitioning and redundant empty rows. Original filenames, checksums and
partial-start provenance are in
[`metadata/rmp26-28-provenance.tsv`](metadata/rmp26-28-provenance.tsv).

Six further MIPLIB 2017 models are `ivu59`, `z26`, and `sorrell3`, `sorrell4`,
`sorrell7`, `sorrell8`. The Sorrell constraints were multiplied by -1 and
their inequality senses reversed to expose positive-unit packing rows.
`ivu59` was repacked and its row comments removed for CBC compatibility;
column names and model data are unchanged. `z26` is unchanged and contains
14 redundant empty rows. Original checksums, transformations, and official
solution links are recorded in
[`metadata/miplib-collection-additions.tsv`](metadata/miplib-collection-additions.tsv).
All six published reference vectors were independently validated against the
distributed models.

Reference objectives are in [bks.tsv](bks.tsv). For `rmp20`–`rmp28`, the
[solution files](solutions/) contain all nonzero values of validated
incumbents in CBC `.sol` format; omitted variables are zero.

## SPPC extension

The extension screened the MIPLIB 2017 collection (1065 models) and the
local `2017+spp` benchmark set (442 models) with `tools/row_scan.cpp`, an exact
raw-row classifier: a set row has only binary columns, all coefficients +1 and
right-hand side 1. Rows whose coefficients are all −1 are normalised before
counting (for example `ramos3` writes covering rows as `−Σx ≤ −1`), but the
models are distributed **unchanged**. A model qualifies when at least 90% of
its nonempty rows are set rows. `tools/add_sppc_cohorts.py --help` assigns the
cohorts in the table above and appends the models, checksums and references.
[metadata/sppc-additions.tsv](metadata/sppc-additions.tsv) lists column types,
empty rows and negated set rows per added model;
[metadata/sppc-exclusions.tsv](metadata/sppc-exclusions.tsv) records the
models left out: the four `wqueens` models (positive weights minimised over
packing rows only, so zero is optimal), `scpj4_scip` (a renamed duplicate of
`scpj4scip`) and `stein9inf` (85.7% set rows).

References for the added models come from the MIPLIB 2017 v36 solution file,
known MIPLIB 3 optima (`enigma`, `l152lav`, `stein27`, `stein45`) or local
reference runs. A local value is marked `optimal` only when its recorded gap
is zero; `supportcase30` is open (`unknown`), and `stein15inf`, `stein45inf`
and `ponderthis0517-inf` are infeasible. Results of the SppGrasp experiments
below refer to the original 62 models.

## CBC SppGrasp experiment

### Latest: full-set candidate confirmation

The [updated report](results/2026-10-28-sppgrasp-auto-confirmation/UPDATED-REPORT.md)
and [PDF](results/2026-10-28-sppgrasp-auto-confirmation/sppgrasp-auto-confirmation.pdf)
cover **564 validated solves**: all 47 models then in the collection, four
matched seeds and three arms, with 1,800 seconds per solve. Every arm uses the
same frozen Nauty-free binary.

| Metric (188 solves per arm) | OFF | Unchanged ON | 500M work + FPump retained |
|:--|--:|--:|--:|
| Validated optimal solves | 104 | 102 | 104 |
| Mean PDI (lower is better) | 0.285123 | 0.201818 | 0.200023 |
| Mean elapsed seconds | 839.42 | 849.18 | 839.85 |
| Runs with no incumbent | 16 | 4 | 4 |

The candidate reduces PDI by **29.85%** versus OFF, preserves **every OFF
optimal solve**, and recovers the two `eilC76-2` proofs lost by unchanged ON.
It uses `-sppGrasp on -sppGraspWork 500 -sppGraspFpump on`; the work limit is
per call and FPump remains available rather than being forced to run.
This supports a **proposed AUTO policy**, not an already implemented default.
Individual regressions remain, runtime is measured slightly higher than OFF,
and the tuning-exposed collection is not an unseen-instance holdout.

The [manifest and metrics](results/2026-10-28-sppgrasp-auto-confirmation/)
include exact provenance and both reporting-only source repairs.
The [release](https://github.com/h-g-s/set-packing-partitioning-instances/releases/tag/sppgrasp-auto-confirmation-2026-10-28)
provides the PDF, complete raw evidence and frozen binaries.
This clean rerun supersedes a preserved 562/564-valid confirmation; failed
and repaired runs were not mixed.

### Original OFF/ON protocol and earlier rounds

The original comparison covers **all 47 instances in the original collection**,
including air03 and models that may not benefit. It compares clean upstream CBC's current
disabled setting with explicit `-sppGrasp on` in the **same frozen binary**.
No solver defaults, heuristic budgets, FPump settings or search ordering are
changed. Internal trigger-policy design is outside the scope of this report.

Each model receives **1,800 seconds of elapsed solve time**, with two matched
seeds (6401, 6402) and serial CBC (`-threads 0`). Sixteen independent processes
use the machine's 16 physical cores; BLAS/OpenMP threads are limited to one.
Off runs precede on runs; repeated off controls on air03, ds and rmp03 measure
timing/load drift. This is a selected structural collection, not a random
population or independent holdout from earlier SppGrasp development.

The report includes proven-optimal counts, missing-incumbent counts, terminal
gaps, elapsed times, time to first incumbent and **primal-dual integral (PDI)**.
PDI is the primary metric: lower is better. Both gains and regressions are
retained. A successful result is not assumed in advance.

PDI uses the complete progress CSV clock, including original-model incumbents
and the global final event, not approximate console timestamps. With horizon
`T = 1800`, gap is 2 without an incumbent, 1 with an incumbent but no usable
dual bound (or opposite-sign bounds), otherwise
`|primal-dual| / max(|primal|, |dual|)`. A proof closes the gap at its actual
timestamp; interrupted runs hold their last gap to T. PDI is
`integral(gap(t), 0, T) / T`. No-incumbent gaps are reported separately, not
misrepresented as finite conventional MIP gaps.

Saved vectors are independently checked for bounds, integrality, row
feasibility and objective consistency using CBC's `cbc_validate_sol`.
Known reference objectives are also used to cross-check proof claims.
Errors, hard timeouts, missing final events and failed validations are explicit;
they cannot silently disappear from a favorable average.

See [the experiment protocol](EXPERIMENT.md) and the report under `results/`
when complete. While the study is running, there is **no aggregate outcome
claim**. Raw logs, solutions and progress histories remain in the experiment
directory and can be archived separately without inflating Git history.

Earlier study: [Nauty-free 30-minute paired rerun](results/2026-10-26-sppgrasp-1800s-nonauty/STATUS.md).
The launcher publishes the final validated tables and figures to that directory,
and attaches raw evidence and frozen binaries to a GitHub release.
The [first round](results/2026-10-26-sppgrasp-1800s/STATUS.md) remains preserved
as incomplete: two Nauty stack-overflow crashes and four missing progress CSVs.
The rerun removes Nauty and fixes initial-LP-stop CSV finalization in both arms;
see its [source provenance](results/2026-10-26-sppgrasp-1800s-nonauty/SOURCE.md).

## Reproduction

Build the dependency stack with `cbc-workspace`'s `config --opt --no-nauty --install`,
using the commits and flags recorded in the experiment manifest. Compile
`tools/extract_features.cpp` against the installed `cbc` and `osi-clp`
pkg-config packages. `tools/curate.py --help` describes the original 403-model structural
screening. Running it rewrites the catalogs and does not reproduce the later
RMP and MIPLIB collection additions. Compile `tools/row_scan.cpp` the same way
(`osi-clp` only) and pass its output to `tools/add_sppc_cohorts.py` to
reproduce the SPPC extension.

`tools/run_study.py --help` runs and validates a frozen paired benchmark.
`tools/report.py --help` regenerates whole-collection statistics and figures
from its raw artifacts. GNU parallel dispatches independent solves.
Reporting requires Python, NumPy and matplotlib; the PDI computation is vendored
unchanged from CBC with provenance in `tools/UPSTREAM.md`.

For the final confirmation, `tools/confirmation_pdf.py --evidence PATH --out PATH`
verifies all 564 per-run PDI integrals against the saved histories and generates
the updated figures, instance-cluster bootstrap and printable Markdown. Run
`pandoc UPDATED-REPORT.md --pdf-engine=xelatex -V mainfont='DejaVu Sans'
-V monofont='DejaVu Sans Mono' -o sppgrasp-auto-confirmation.pdf` from its output
directory to regenerate the PDF.

## Sources, citation and licensing

Original application models contributed by the collection maintainer, new
scripts and documentation are provided under **EPL-2.0** (see [LICENSE](LICENSE)).
MIPLIB models and the other third-party benchmark models (OR-Library and
collected benchmarks, licensed as "Original source terms" in `instances.tsv`)
retain their **original authorship and terms**; this repository does not
relicense third-party models as EPL-2.0. Each model's attribution is
listed in `instances.tsv`. Source details unavailable for contributed models
are left unspecified rather than invented.

MIPLIB 2017: https://miplib.zib.de/ and its
[download page](https://miplib.zib.de/download.html).
Please cite:

> Gleixner et al. (2021). *MIPLIB 2017: Data-Driven Compilation of the 6th
> Mixed-Integer Programming Library*. Mathematical Programming Computation.
> https://doi.org/10.1007/s12532-020-00194-3

Reference objectives use the official MIPLIB solution files v37 and v38, the local
collection's BKS table, and the solver runs cited for the later additions.
A best-known value is **not** necessarily a proven optimum.
Models and references are supplied without warranty.
