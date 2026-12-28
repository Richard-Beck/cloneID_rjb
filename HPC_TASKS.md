# HPC task requests

## cid-crowd-edge-01

Test whether r2 cells keep dividing at higher local crowding than r1 and r3 cells in the SNU-668 r-selection images.

- Follow `AGENTS.local.md` and `rk_selection/.internal/README.md` before analysis.
- Inputs: the existing verified CLONEID anaMorph masks and per-cell features used for Figure 1 (I–K) of the staged review set, passages A34–A53 for r1, r2 and r3, at first follow-up and the following visit of each passage. Use only existing segmentation from CellSegmentations; do not resegment.
- For each cell, compute neighbour coverage of an 8-px exterior band, as in Figure 1I.
- Proliferation readout, in order of preference: (a) mitotic or rounded-cell fraction if a classifier output already exists; (b) per-group growth between consecutive visits of the same well (log2 change in group cell count per day), with the group's mean neighbour coverage at the earlier visit.
- Report, per lineage and passage window (A34–48, A49–53): the readout binned by neighbour coverage (10-point bins), and the coverage at which the readout falls to half its uncrowded value, with passage-resampling 95% intervals. Also report hull occupancy and the separated-part fraction per window as a consistency check against Figure 1B–C.
- Limits: 4 CPUs, 2 hours, no Slurm array larger than 20 tasks. No new downloads.
- Success criterion: the half-readout coverage for r2 compared with the mean of r1 and r3, with intervals.
- Deliverable: a brief, public-safe PASS/FAIL/BLOCKED status in a result entry below this request, with a commit subject beginning `[HPC result] cid-crowd-edge-01`. Keep the numerical results, figures and any unpublished findings local in the research checkout, and report where they are without internal paths. Do not change staged or core figures.

### Result

**BLOCKED.** The requested comparison could not be estimated reliably from the available inputs. The local r/K selection review folder contains the report and supporting checks under `throwaway/cid-crowd-edge-01`. Staged and core figures are unchanged.

## cid-data-inventory-01

Document which SNU-668 r/K selection imaging data exist, so that later requests ask only for analyses the data can support. Then assess
whether the summarized data reachable from the repo should be augmented.

- Follow `AGENTS.local.md` and `rk_selection/.internal/README.md` first. Use only CellSegmentations and the local manifests. No new downloads,
  no resegmentation.
- Part 1, inventory. For r1, r2 and r3 (and the K lineages where the same products exist), passages A1–A55, record what exists:
  - original TIFFs, overlay-only images with validated peak-channel reconstructions, and verified anaMorph masks;
  - for each passage: number of well visits, the estimated age of each visit since transfer, and fields per visit;
  - per-cell features already computed (for example area, shape, position, channel intensities), and whether any of these exist:
    a mitotic or rounded-cell call, a DNA-content or size-mode call, cell tracking or matched fields between visits of the same well;
  - which quality screen covers which passages (original cohort, per-label screen, retrospective field review), as in the
    `rk_selection/README.md` section on image quality.
- Part 2, assessment. Say whether the summaries now reachable from the repo are enough for the analyses in the staged figures and in
  cid-crowd-edge-01. Propose what to add, for example a compact per-cell or per-group table with position, area, neighbour coverage and any
  mitotic or size-mode call. For each proposal, say where it should live (Git, or local only under AGENTS.md), its size, and which questions it
  would make answerable. Do not build the tables in this task.
- Limits: 4 CPUs, 2 hours, no Slurm array larger than 20 tasks. No change to staged or core figures.
- Deliverables:
  - In Git: a public-safe data-availability page, `rk_selection/DATA_AVAILABILITY.md` or a section of `rk_selection/README.md`. It lists product
    types, which passages, lineages and visits each covers, and which per-cell fields exist. No paths, manifest contents, private provenance or
    unpublished results.
  - Locally: the full inventory and the Part 2 proposals, reported without internal paths.
  - A brief status entry below this request, with a commit subject beginning `[HPC result] cid-data-inventory-01`. If the earlier block of
    cid-crowd-edge-01 came from a missing input, name which one in public-safe terms.

### Result

**COMPLETE.** The [availability guide](rk_selection/DATA_AVAILABILITY.md) covers the r and K series.
The local r/K review named `cid-data-inventory-01` contains the full inventory and proposals.
The earlier crowding comparison lacked a linked mitotic or rounded-cell call and enough matched groups
with an uncrowded reference across lineages and windows. No figures changed.
