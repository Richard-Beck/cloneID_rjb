# Execution environments

Work from the repository root. Check available conda environments before installing dependencies.

| Task | Requirements |
| --- | --- |
| Inspect documentation and pilot results | A browser or local checkout. The approved PNG and PDF are in the [figure folder](u01_calibration_draft/latest/README.md). |
| Check the baseline runner | Linux and Python with NumPy. The [synthetic check](../PROJECT.md#check-the-public-workflow) uses temporary fixtures. |
| Rebuild the figure | Python 3.10 and the [pinned packages](u01_calibration_draft/latest/requirements.txt) for pixel comparisons. |
| Prepare metadata or notebook evidence | [Local snapshots](skills.md), Python and R as required. The notebook export script also uses Beautiful Soup. Automated notebook compression and ingestion use the Codex CLI. |
| Work with microscopy | Access to [CellSegmentations](imaging-data.md) and a machine-specific mount. |
| Fit the SUM-159 models | Prepared data, scientific Python, two compatible external PhysiCell engines and sufficient compute and storage. See the [runner requirements](../.codex/skills/physicell-modeling/scripts/baselines/README.md). |

Run agent R commands through `scripts/agentRrunner.sh`. The wrapper uses Apptainer and a configurable `CONTAINER_URI`.
A live core-data refresh requires DBI, RMariaDB and digest. Joint-state growth models also use TMB and a C++ toolchain.
Keep database credentials outside the repository. The [refresh workflow](../.codex/skills/cloneid-database-data/workflows/refresh-core-data.md)
describes the default `~/.config/cloneid/db.env` with mode `600`.

On RED, read [the project limits](../AGENTS.md) before launching work. Substantial compute jobs use Slurm.
The [example configuration](../examples/sum159/baseline.json) disables scientific execution by default.
