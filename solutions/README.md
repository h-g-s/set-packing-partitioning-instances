# Reference solutions

Each `.sol` is a complete feasible assignment in sparse CBC format: each
line after the header lists an index, column name and value; unlisted
columns are zero. The matching `bks.tsv` record distinguishes solver-proven
optima (`optimal`) from validated incumbents without a proof (`best_known`).
The repository's `tools/cbc_validate_sol.cpp` checker validates the vector
against the original MPS, including the objective, rows, bounds and integrality.

For `rmp26` and `rmp27`, the supplied partial starts are preserved in
`starts/`. Setting omitted variables to zero left 20 and 55 partitioning
rows uncovered, respectively. Each missing row was covered by its cheapest
available singleton column, yielding complete vectors independently validated
against the original models. No start was supplied for `rmp28`.

The `rmp26`–`rmp28` reference vectors originate from one-hour standalone CBC
SppGrasp runs on Artemis, using four threads per instance, seed 6401, and CBC
`2.933-385-g7754f098` (binary SHA-256
`af3a98364588afcbcc473dd27c349737825080e7686210e67e4aead9d1bc1d2a`).
The runs used validated incumbents from approximately 10-second SppGrasp
runs on `sdust`. Those short runs started from the completed supplied vectors
for `rmp26` and `rmp27`, and without a start for `rmp28`. A second one-hour
run with seed 6402 and the first-round incumbent as a start improved `rmp28`;
the other two objectives did not improve. A further two-hour `rmp28` run,
using 16 threads, seed 6403 and the second-round incumbent as a start, found
the current reference. These validated incumbents are not optimality proofs.

The `rmp20`–`rmp25` references were sought on the original models, before
implicitly binary continuous variables in `rmp23`–`rmp25` were declared
binary (see the [repository README](../README.md)). The reference solutions
remain feasible for the updated models.

The references were sought on an AMD Ryzen 9 9950X3D2 workstation
with CBC `2.933-222-gadcebaba-dirty` (frozen executable SHA-256
`7658e5077813e33a933db20451d3d3ec2b0ac1a329e336a783909dc48a8141bf`),
HiGHS 1.15.1 and SCIP 10.0.2. The main runs used up to 3,600 elapsed seconds
and 15,000,000 nodes per solver and model, zero requested absolute and
relative MIP gaps, three CBC threads and one thread per HiGHS and SCIP run.
Floating-point solver tolerances still apply. CBC used LP and MIP seeds 1;
HiGHS used seed 1; SCIP used random seed shift 1.

For the two harder models, `rmp24` and `rmp25`, extra candidates come from
a 180-second CBC run and warm-started root-only CBC runs with seeds 2 and 3
(`-maxNodes 0 -seconds 900`). The latter set `-threads 3 -sppGraspThreads 0`
for three parallel restarts and relax the stopping limits to
`-sppGraspWork 30000 -sppGraspNoImprove 20000 -sppGraspTime 180`.
An additional single-thread SCIP run uses
feasibility emphasis, seed shift 2 and the short CBC run's incumbent.

| Instance | Warm start | Best relaxed SppGrasp incumbent |
|---|---:|---:|
| rmp24 | 218159.71318917 | 216233.42259663 (seed 2) |
| rmp25 | 354177.81241247 | 351163.78436146 (seeds 2 and 3) |

These are improvements over the input incumbents, not a controlled
comparison of heuristic settings. Neither root-only run proved optimality.

In the one-hour reference runs, CBC, HiGHS and SCIP agreed on the optima for
`rmp20`–`rmp23`. CBC proved `rmp25` optimal at `346402.29299573`, and SCIP
found the same objective without proving it. For `rmp24`, HiGHS found the
best validated incumbent (`204414.13854269`), while SCIP reported the
strongest lower bound (`200377.64182227`). No solver proved optimality.

Six warm-started overnight runs for `rmp24` (two configurations each of CBC,
HiGHS and SCIP, about 8 hours 5 minutes per configuration) all reached their
time limits. Both HiGHS configurations found the new validated incumbent
`204322.22134347`. The default CBC run reported the strongest lower bound,
`202292.8545` (progress CSV precision). The combined gap is 0.993% relative
to the incumbent; optimality is still unproven.

The three supplied MIP starts selected binary variables but omitted
continuous values. The reference workflow also fixed the binary decisions
(including the omitted binaries at zero) and optimized the remaining
continuous variables. Those feasible baselines and the first incumbent
events attributed to SppGrasp are recorded separately in
[`metadata/sppgrasp-additions.tsv`](../metadata/sppgrasp-additions.tsv).
The table's SppGrasp objectives use the precision of CBC's progress CSV;
they show applicability, not a measured improvement over a no-SppGrasp
control.
