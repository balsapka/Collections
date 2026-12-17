# Pilot code updates, part C (Sonnet): analyse the part B PROD run

Repo `retail.collections.risk_profiling`, branch `feature/persona_finalisation`. The pilot code was updated in two
sessions (parts A and B) and run in PROD; I have committed `results_<model_id>.*`. Read
`pilot_design/pilot_methodology_grr.md` (the spec, the master), `tmp_validation/pilot_final/summary_part_a.md` and
`tmp_validation/pilot_final/part_b_notes.md`. Do not change the pilot logic; if the run shows a code error, describe
it (file, line, effect) and stop, so I can decide.

## What to check

- The run finished for both model_ids and every output the spec needs is there: monthly book rates per group, the
  decision row with CUPED and plain differences and 95 % range, the money row, bands and (cards) yield levels.
- K2: A/A average uplift near zero, share of runs whose range excludes zero near 5 %, range width vs real spread near
  1; detectable uplift overall and per band, CUPED and plain; the clustering comparison. Flag anything off.
- First-try balance pass rates per product and draw type (launch, monthly); for loans, with inherited customers.
- Inherited loan customers per loans draw vs the part A K3 figure; they must agree.
- Totals tie: customers drawn = control + persona; control share near 20 % per draw (loans: about, after inheritance);
  no customer in two groups; book principal per month consistent with the population counts.

## Hard rules

- **No Spark test runs in UAT** (they always time out). Check with `py_compile`, black, ruff and pure-Python tests of
  the stats layer only. The PROD run is the Spark test; expect to fix errors from it.
- Data only through `catalog.load(...)`; no `spark.read`, no paths. `model_id = catalog.load("params:model_id")`,
  never hardcoded, and in every output filename. I switch `model_id` in `globals_dev.yml`; cc_60_180 runs first,
  rl_60_180 second (loans needs the cards register).
- Committed results are aggregates only. Hashed keys and the register go to the same `out_dir` outside the repo as
  before, never into git.
- No changes to Kedro pipelines, catalog or registry; only the pilot folders, `tmp_validation/`, the analysis plan,
  TASKS and the methodology document.

## Deliverable

`tmp_validation/pilot_final/summary.md`, at most 40 lines: verdict per check above with key numbers; the new
section 4 detection rows (Customers at launch, Today, Smallest detectable change, Relative to today, for the rows the
spec shows) and A5 A/A rows, ready to paste; any figure that differs from the spec (old -> new, section); anything
in the code that still differs from the spec. Update `pilot_design/analysis_plan.md` and `docs/context/TASKS.md` if
part B changed what they describe.
