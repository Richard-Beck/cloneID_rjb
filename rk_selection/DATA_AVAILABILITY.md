# SNU-668 r/K selection imaging availability

Use this guide to choose a lineage, passage and visit before requesting an analysis. It covers the
10× phase series labelled A1–A55. The images, masks and measurement tables stay local.
The public figures and their captions give selected summaries.

**Visit 0** is the first image labelled seeding. **Visits 1, 2, …** are follow-ups in the same well.
These numbers indicate order, not days since transfer. Most visits have four fields. A repeated
tile name does not establish that the camera returned to the same location.

## r1, r2 and r3

All three lineages share the following schedule. Each entry gives passage numbers. A dash means
no images of that type. Every available field in both columns has a verified CLONEID anaMorph
label mask. For overlay-only fields, the validated peak-channel method recovers a phase image.

| Visit | Original TIFF | Overlay only, reconstructed |
| --- | --- | --- |
| 0 | 1, 15, 20, 22, 27–55 | 2–14, 16–19, 21, 23–26 |
| 1 | 1, 5, 15, 22, 26–55 | 2–4, 6–14, 16–21, 23–25 |
| 2 | 1, 6–7, 14–15, 21, 26–27, 29–30, 32, 34–35, 37, 42–44, 47–48, 50–51, 53–54 | 2–5, 8–10, 12–13, 17–20, 24 |
| 3 | 1, 4, 14–15, 29, 44, 48, 50, 54 | 2–3, 5, 8–9, 12, 17, 20 |
| 4 | 1, 14, 29 | — |
| 5 | 14, 29 | 1 |

- Visit 0 has three fields at A28 in each lineage and at A33 in r2. It has two at A46 in r1.
- At A11 and A16, visits 0 and 1 reuse the same images. At A45, r2 and r3 share one visit 0 image.
  Avoid treating these as independent observations.
- Estimated transfer ages cover A1–A53 with timing concerns at A11, A16 and A33. At A32, visit 1
  has a camera-time estimate only, outside the staged timing series. A54–A55 have transfer bounds
  and may represent endpoint expansion. Analyse them separately when comparing ordinary passages.

### Measurements and quality checks

Coverage below applies to all three r lineages. Some measurements require complete objects or
sufficient image support. A field can have masks without a usable value for every label.

| Product | Passage and visit coverage | Available information |
| --- | --- | --- |
| Native objects | All imaged visits, A1–A55 | Label, area in pixels, centroid x and y, image support and review information where scorable |
| Per-label image screen | All imaged visits, A1–A53 | Repeated background-like patches trigger exclusion. Weak or unscorable labels stay flagged. A54–A55 remain unscreened. |
| Spatial groups | Timed visits at A1–A53 except A11, A16, A33 and A32 visit 1, omitting the shared A45 image | Field-local memberships before and after screening, group counts, positions and sizes |
| Local geometry and phase signal | Same visits as spatial groups, plus A54–A55 | Neighbour counts, scaled nearest-neighbour distance, completeness, mean phase intensity, standard deviation and mean and peak local contrast |
| Shape and phase texture | A41–A55, all available visits | Circularity, solidity, aspect ratio, eccentricity, local density, contrast, gradient, fine texture and skew on eligible objects. Stock resemblance scores cover a subset. |
| Neighbourhood measurements | Visit 1 at A17–A25 and A34–A55 | Exterior bands at 3, 8 and 18 pixels, local coverage and neighbour counts |
| Crowding comparison | Visits 1 and 2 where present at A34–A53 | 8-pixel band coverage, edge and review flags, group membership |
| Older detection tables | All visits except A32 visit 1, with partial data at A1 visit 0 in r1 and r2 | Centroid, area, perimeter, roundness, axes, orientation, extent, solidity and minimum, maximum and mean values without a named channel. These detections have separate object identities. |

The original Figure 1A–E and Figure 2 keep their historical cohorts. Figure 1 uses visit 1
through A53 except A11 and A16. The comparable group panels also omit A14, A15 and A29.
Figure 2 uses panel-specific timing, overlap and harvest subsets. Its variant uses the per-label
screen for group measurements. Figures 3–4 use retrospective whole-field review of the local
geometry cohort, including endpoint checks. Dropping a field affects all its labels.

### Which visits have registered fields?

Each entry lists passages with at least one supported field overlap between those two visits of
the same well. An unlisted combination has no confirmed overlap in this series. Only some overlaps
support following a spatial group. The earlier crop studies and later full-field assignments have
different selection rules. There is no validated series of individual cell identities or divisions.

| Visits | r1 | r2 | r3 |
| --- | --- | --- | --- |
| 0 → 1 | 3, 8, 12, 19, 27, 31–32, 39, 44, 50 | 4, 8, 10, 12, 32, 39, 41, 47–48, 50, 52 | 3, 7–8, 10, 20, 24, 27, 36, 43, 45 |
| 0 → 2 | 2, 6, 17–18, 24, 30, 43, 48 | 12, 30, 34–35, 42 | 3, 6–7, 12 |
| 0 → 3 | 9, 12, 48, 50 | 1, 3, 5, 17, 48 | 5, 8 |
| 1 → 2 | 6, 8–10, 12, 30, 37, 43, 51 | 9, 12, 26, 29–30, 32, 48 | 1, 7–8, 10, 12, 21, 26, 34–35, 37, 43, 48, 51 |
| 1 → 3 | 12, 29, 44, 50 | 3, 9, 14, 44, 48, 50 | 1–3, 8–9, 12, 17 |
| 1 → 4 | — | — | 1 |
| 1 → 5 | 29 | — | — |
| 2 → 3 | 5, 9, 12, 48, 50 | 9, 17, 48 | 12, 50 |
| 2 → 4 | 14 | — | — |
| 3 → 4 | — | 14, 29 | 1 |
| 3 → 5 | 29 | — | — |
| 4 → 5 | 14 | 29 | 1 |

## K1, K2 and K3

Each passage has visits from 0 through the last number shown. K3 skips visit 5 at A8.
A35 follows a break. No corresponding A36–A55 series was found. Transfer ages are uncertain.
At A1–A34 the preceding observation can give an upper bound if it preceded transfer.
At A35 only intervals since the first image are available.

| Last visit | Passages |
| --- | --- |
| 1 | 28–30, 32–33 |
| 2 | 16, 19, 31, 35 |
| 3 | 2–3, 10, 13, 15, 20–23, 26 |
| 4 | 4–5, 11–12, 17–18, 24–25, 34 |
| 5 | 1, 14, 27 |
| 6 | 6–8 |
| 7 | 9 |

**Original TIFFs** cover all observed visits at A16–A35. Earlier coverage is A1 visits 0–4,
A4–A5 visit 4, A9 visits 3–7, A10 visits 0, 1 and 3, A12 visit 1, and A13 and A15 visits 2–3.
K3 also has TIFFs at A13 visit 1 and part of A15 visit 1. The remaining fields have legacy
overlays only. Some visits have fewer than four fields.

**Legacy object measurements** cover the observed fields except A18 visit 2 in all lines and
A33 visit 0 in K3. A1 visits 0–4 have centroid, region, area, perimeter and roundness.
Other tables add aspect ratio, extent, solidity, equivalent diameter, axes, orientation and
minimum, maximum and mean values without a named channel. No validated peak-channel recovery,
verified anaMorph masks, corresponding r-series quality screens or confirmed cross-visit
matches were identified for these K lineages.

## Limits on cell-state questions

Neither series has a verified per-cell mitotic or rounded-cell call, DNA content, ploidy or
size-mode assignment linked to these images. Roundness is continuous. Area thresholds are
descriptive. Reporter images and flow measurements concern separate samples. No calibrated
per-cell fluorescence or DNA-channel intensities were identified for this phase series.

A crowding-dependent growth comparison needs either a validated cell-state readout or enough
matched groups spanning both uncrowded and crowded conditions across passages. The available
visit 1 to visit 2 matches do not cover that comparison across all requested lineages and windows.
