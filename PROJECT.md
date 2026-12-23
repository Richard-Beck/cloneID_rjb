# cloneID project guide

How do cancer cell populations change over repeated passages, and which changes in cell behaviour could explain what we measure?
We follow related cultures through time. The same final cell count can arise from differences in how many cells were seeded,
how quickly they divided, how many survived or how long they grew. Lineage records, laboratory notes and microscopy help
distinguish those possibilities.

Read the [daily work log](WORKLOG.md) for the latest requests and where they ended. Before working in a checkout,
read [AGENTS.md](AGENTS.md) for local instructions, data handling and compute limits.

## Research in progress

**SNU-668 selection.** The current r/K selection work compares lineages propagated under different density regimes.
Why do early-passage cultures appear to get ahead just after reseeding, only for later-passage cultures
to overtake them a few days later?
We distinguish how many groups appear after replating from how rapidly established groups expand.
Spatial models let us ask how crowding and attachment to the plate might affect both processes.
Neighbouring cells in an image can come from different founders, so group size alone cannot establish ancestry.

Read the [guide to the staged figures](rk_selection/README.md) alongside the
[Figure 2 variant](rk_selection/staging/02_growth_trends_variant.png) for the day-one to day-three comparison.
The review set includes both versions of Figure 2. The five PNGs remain candidates for review.
In the shared research checkout, consult `AGENTS.local.md` and `rk_selection/.internal/README.md` before analysis.
Raw data, exploratory comparisons, reproduction materials and review decisions stay local.

**SUM-159 modelling.** The [hypoxia pilot](examples/sum159/README.md) asks which cells should share model parameters.
One fit groups cells by recorded ancestry. The other groups them by genomic state inferred with chromosome measurements.
Both pilots are complete. The [approved figure and legend](docs/u01_calibration_draft/latest/calibration.md)
show what each model predicts. A separate attempt to repeat fitting from scratch exhausted storage.
The runner now bounds storage use. A successful fresh campaign remains unverified.

## What you can do with the access you have

| Access | Starting point |
| --- | --- |
| Public repository | Inspect the [study design and fits](examples/sum159/README.md), reproduce the [figure](docs/u01_calibration_draft/latest/README.md) with the pinned Python packages, or run the synthetic check below. |
| Decrypted collaborator snapshots | [Set up the tables and notebooks](docs/skills.md), [trace lineage relationships](.codex/skills/cloneid-database-data/references/cleaned-metadata-reference.md) and [check the experimental design](.codex/skills/ingest-lab-records/references/identify-experimental-instances.md). Get the password separately. |
| CellSegmentations mount | [Resolve the imaging inventory](docs/imaging-data.md) against the local mount. Check the acquisition, scale and segmentation provenance for each field. The snapshot contains an inventory only. |
| Prepared study inputs, compatible engines and cluster access | Follow the [modelling workflow](docs/workflow.md) to plan a fit and check [environment requirements](docs/environment.md). The RED cluster uses Slurm for substantial jobs. |

### Check the public workflow

From the repository root on Linux with Python and NumPy installed, run

```sh
python scripts/run_baselines.py mock --config examples/sum159/baseline.json --output tmp/baseline_mock
```

The check exercises the runner with synthetic inputs and reports any setup failures. It runs no fits or simulations and
submits no jobs. For a numerical check on real pilot results, the [figure bundle](docs/u01_calibration_draft/latest/DATA_BUNDLE.md)
includes the saved measurements and predictions needed to reconstruct the displayed scores. Fresh fitting requires the
full prepared observations and experimental design.

## From a question to evidence

1. Identify the relevant lineages, experimental conditions and comparison. Use recorded transfers and notebook evidence
   to distinguish observed times and counts from estimates.
2. Decide what each measurement can tell you. For example, a count from a photographed field and a whole-vessel harvest
   have different sampling units. Preserve that distinction when comparing predictions with measurements.
3. For a modelling question, specify the proposed mechanism and the baseline it changes. Compare the predictions under
   the same observation rules. Record what was fitted, what was held out and which assumptions could change the conclusion.

The [repository overview](README.md) covers data preparation and record maintenance. The [workflow guide](docs/skills.md)
links to the individual procedures and scripts. They can be read independently of the assistant used to work on the project.
