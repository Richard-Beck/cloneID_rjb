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
