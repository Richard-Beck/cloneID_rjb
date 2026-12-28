# SNU-668 r-selection | Guide to the staged figures

[Check imaging availability by lineage, passage and visit](DATA_AVAILABILITY.md) before requesting an analysis.

**Why do early-passage cultures appear to get ahead just after reseeding, only to fall behind a few days later?**
Start with [Figure 2, variant](staging/02_growth_trends_variant.png), panels C–F. Near day 1, early passages
have more multicell groups per photographed field. Near day 3, the two eras have almost the same number of
multicell groups, but the groups in later passages are larger. This distinction matters when asking whether
selection changed establishment, subsequent expansion, or both.

These five images are the 21–22 December 2026 review set. The two versions of Figure 2 answer different
questions. Both remain candidates for the same slot. Select a figure name to open the full-resolution PNG.

| Figure | What to look for |
| --- | --- |
| [1 · Cell size, colony organisation and DNA content](staging/01_size_DNA_morphology.png) | When does r2 diverge from r1 and r3? What can its cell areas tell us about DNA content? |
| [2 · Net growth and timing](staging/02_growth_trends.png) | How do estimates change with the clock, field selection and harvest interval? |
| [2 variant · Group number and size](staging/02_growth_trends_variant.png) | Where does the early lead come from, and what changes by day 3? |
| [3 · Compression and the starting population](staging/03_compression_model.png) | Can crowding explain the slowdown? Could the largest early groups have grown from single cells? |
| [4 · Whole-genome doubling and alternatives](staging/04_wgd_model_comparison.png) | Which models predict the measurements, and how often do they produce a persistent size gap like r2’s? |

## Reading the experiment

**Two clocks run through the figures.** A passage number, such as A34, locates a culture in the serial
selection experiment. Day 1 or day 3 gives its estimated age since the most recent transfer. Compare eras at
the same age to study changes across passages. Compare ages within an era to study growth after reseeding.
The growth figures use four eras, A1–16, A17–33, A34–48 and A49–53. Figure 1 highlights narrower windows.
The three r-selected lineages, r1, r2 and r3, recur throughout. Successive passages are related observations.

**What the camera measures.** A field is one 10× view. A visit is a set of fields from one well at one time.
One segmented object contributes one apparent cell. A spatial group collects nearby objects in the same field.
The grouping procedure fits filled circular Gaussian mixtures, sharing information about group radii across
the fields of a well visit while keeping memberships local. One group may contain several founders. A selected
field may contain more groups than a typical part of the vessel. A count per field therefore measures local
abundance. A Countess reading at harvest measures a different sample of the culture.

**Image quality.** The r1–r3 measurements use CLONEID anaMorph masks with original TIFFs where available and
validated peak-channel reconstructions where only overlays survived. The versions below use different quality
checks. Figure 1A–E and the original Figure 2 retain their original cohorts. The Figure 2 variant screens
individual labels. Figures 3–4 use a retrospective field review. These choices can change absolute counts.
The panels are historical analyses of overlapping data, so agreement between panels has limited independence.

**Why most comparisons stop at A53.** Seeding coverage rose from about 3–5% across the three lineages at
A53 to 19–22% at A54 and 42–57% at A55. The timing is consistent with expansion for RNA collection, although
the protocol change is unconfirmed. Those passages help trace ancestry and endpoint composition. They are poor
comparators for ordinary low-density reseeding. Figure 1 separates them where relevant and Figure 4 checks
what happens if they are scored under the usual density assumption.

## Figure 1 · Divergence in size and colony organisation

[Open Figure 1 at full resolution](staging/01_size_DNA_morphology.png)

**A–C · Size, compactness and separation.** Read these three rows together. A averages passage medians of
individual projected cell area at the first follow-up. The series includes 612 fields. The first follow-up
need not be the same age in every passage. B measures the fraction of the convex hull around a group filled
by cell masks. A lower value can arise from gaps between parts of a group or from looser packing within a
connected group. C counts groups that remain separated after expanding the masks by three pixels. These
comparisons use 1,710 complete groups of at least four cells across 48 comparable passages.

At A34–48, r2’s hull occupancy averaged 5.1 percentage points below the mean of r1 and r3. At A49–53 the gap
widened to 10.8 points. Restricting the comparison to connected groups gave gaps of 5.2 and 5.5 points.
The late widening thus coincides with an increase in visibly separated groups. Static gaps cannot tell us
whether cells moved apart, attached differently or arose from separate founders.

**D–E · Distributions and examples.** D gives equal weight to each passage’s area distribution. At A17–25,
smaller r1 and r3 cells contribute to the contrast. At A49–53 the r2 distribution extends towards larger areas.
In E, read across a triplet to compare lineages at a shared passage and visit. Cyan traces cells and gold
traces the hull. The upper number is the cell count and the percentage below is hull occupancy. The 16
triplets span four passage windows and contain 6–19 cells per example. Selection favoured similar counts and
a range of compactness. The examples illustrate shapes and gaps. Use B–C for frequencies.

**F · Endpoint DNA signal.** The coloured histograms show r lineages. Grey curves show K lineages paired
by index for display. In the April 2024 cytometry sample, 11 days after the last A55 image, r2 had
61.0% of events in the 4C gate, compared with 13.3% for r1 and 11.2% for r3. DNA signal changes during
the cell cycle. These gates alone cannot identify a genome-doubling event or date one to a passage.

**G–H · Which descendants were measured?** G follows the ancestry of later reporter stocks and shows DNA
content after expansion of sorted material. Four r2 cultures arose from the December sort. Only the 8N branch
continued to the r2 reporters. The labels 2N, 4N, 6N and 8N describe the original sorting gates. After expansion,
the most populated DNA gate was 4C in every fraction. H shows substantial overlap of their projected areas.
Consequently the expanded 2N fraction cannot supply a pure low-DNA reference. Imaging and flow cytometry
sampled different cells.

**I–K · Matching local crowding.** I measures how much of an eight-pixel band outside a focal mask other
cells occupy. Teal marks neighbouring cells and gold marks background. J compares reporter stocks within
date and ten-percentage-point bands of neighbour coverage. Dates receive equal weight within each reporter.
K gives the matched medians. For GFP the r1 and r2 medians are 799 and 1,918 square pixels. The direction
also holds for GFP-puro and mCherry. Matching reduces one explanation based on local crowding, while
differences in cell cycle, spreading and the history of the reporter stocks remain possible.

**L · How well do those stocks describe historical r2?** One model mixes r1-like and r2-like reporter area
distributions after adjusting for neighbour coverage. Another rescales the r1 distribution. At A49–53 the
mixture assigns 40% weight to the r2-like template. The maximum cumulative-frequency gaps on omitted passages
are about 18 percentage points under either model. The weight measures resemblance to a later stock.
It cannot be read as the fraction of genome-doubled cells.

## Figure 2 · Net growth, harvest yield and timing

[Open the original Figure 2](staging/02_growth_trends.png)

**A · Average net growth over the observed interval.** Each lineage and passage gets a separate straight-line
fit to log2 mean cells per field against time. A slope of one means a doubling per day. Of 150 fits, 45 rely
on just two visits. A common exploratory outlier rule excludes nine rates. The prominent r2 point at A34–38
then uses only A34 and A35. Rates can change because different parts of the growth curve were photographed.
The peak warrants particular caution.

**B and D · Why harvest counts can rise without a higher average rate.** B averages 138 available terminal
Countess readings over 47 passages. D shows the interval from the previous harvest to the next harvest
(navy), the seeding record (orange) and estimated physical replating (teal). The seeding record can coincide
with first imaging, after the actual transfer. Longer harvest intervals at A49–53 give cells extra time to
accumulate. Compare the raw rise in B with the interval-adjusted analysis in variant B.

**C · The crossover.** A Gompertz curve for each era summarises the mean number of cells per field over the
first four inferred days. Its initial level, growth rate and rate of slowing can all differ. The early-era
curve starts higher. The A34–48 curve overtakes it between days 2 and 3. The points on these curves are fitted
values at integer days. The variant displays individual well visits and limits each curve to observed ages.
For A49–53, only 21 visits span days 0.58–3.48. The original day-four point extrapolates beyond that range.

**E · A check using overlapping image regions.** After registering image pairs, count cells within the
footprint shared by both frames and use elapsed image time. This avoids estimating day zero for the rate.
The dashed line uses 137 measurable pairs. The solid line retains 125 after filtering. Orange ticks locate
excluded rates. Only A37 r1 and r3 survive this filter at A34–38, so this panel cannot independently confirm
the r2 peak in A. Cells may also cross the boundary of the shared region.

## Figure 2 variant · Where the early lead changes hands

[Open the Figure 2 variant](staging/02_growth_trends_variant.png)

The clearest comparison is era 1 (A1–16) against era 3 (A34–48). Era 4 is later still, but only two passages
contribute near day 1 and three near day 3. Its day-three visits average 80 hours. Treat it separately.
The table below uses the screened observations underlying C–F. The paired numbers always give **era 1 / era 3**.

| Time after replating | Mean age, hours | Passages | Cells per field | Multicell groups per field | Median cells per multicell group |
| --- | ---: | ---: | ---: | ---: | ---: |
| Day 1 | 24.5 / 21.9 | 11 / 9 | 17.0 / 6.4 | 3.70 / 1.11 | 3 / 3 |
| Day 2 | 49.5 / 49.2 | 11 / 13 | 33.7 / 28.1 | 4.64 / 3.67 | 5 / 7 |
| Day 3 | 72.1 / 72.3 | 12 / 10 | 56.9 / 80.1 | 4.56 / 4.49 | 8 / 14 |

On day 1 the two eras have the same median multicell group size. The early fields contain **more groups**.
By day 3 the number of multicell groups has converged. The later fields contain **larger groups**.
Those statements refer to different summaries. Multiplying a median group size by a mean number of
groups will not recover the cell count, especially when a few very large groups contribute many cells.

**A · When did the clock start?** The navy interval measures time between harvests. Teal estimates the
delay from the preceding harvest to physical transfer, using microscope clocks, records, colony information
and assumptions about timing. Its era means are around three quarters of a day. That value can include
clock discrepancies. It does not document an 18-hour wait at the bench. At A11 and A16 only the timing
bounds and prior inform the estimates. The dated growth analysis excludes these passages and A33, with
additional omissions for an untimed visit at A32 and a shared tile at A45.

**B · Harvest yield at a common interval.** The analysis uses 132 terminal readings paired to image visits
across 45 passages. A regression on log2 readings adjusts the interval between harvests to four days.
The fitted increase per ten passages is 14.8% (approximate 95% interval 7.2–22.9%). Restricting the analysis
to A48 and earlier gives 10.1%. The direction supports higher later yields. Unknown starting counts and
incomplete information about units limit the biological interpretation.

**C–D · Abundance after transfer.** C shows well visits and fitted curves. Its day-one and day-three
annotations summarise observations close to those ages. D separates apparent singletons from groups of
two or more. Near day 1 the singleton counts are similar, 2.46 versus 2.70 per field. Groups of 2–7 cells
account for 11.1 versus 3.3 cells per field and explain much of the early lead. A higher initial count
could reflect more cells plated, transfer of pre-existing clusters, earlier recovery or the choice of
photographed fields. A higher count alone cannot identify a faster initial division rate.

**E–F · How the size distribution changes.** Each day uses a shared visit within 12 hours of the target
for all three lineages. E gives the percentage of all groups at each size, with singletons printed separately.
F expands the day-three comparison. Its median excludes singletons and includes groups larger than the plotted
range. The fraction of all groups with 2–7 cells falls from 34.2% to 18.4% in era 3 versus era 1.
That direction holds in all three lineages. Exactly 16 cells rises from 1.8% to 7.1%. This peak was noticed
after inspection. Several founders can contribute to one group, so 16 cells need not represent four successive
divisions of one founder.

**G · Apparent expansion between days 1 and 3.** The model allows preferential centring of images on larger
groups. Estimated growth of mean group size is 0.76, 0.94, 1.43 and 1.29 doublings per day in eras 1–4.
The era 3 minus era 1 contrast is +0.66 (95% passage jackknife interval +0.38 to +0.94). It remains positive
with all labels retained (+0.38), a stricter screen (+0.64) or time measured from the prior terminal record
(+0.50). The model overpredicts small groups in era 3. Read the measured distribution in F alongside the fit.

**How much does the evidence establish?** The image check removed 1,668 of 104,837 labels in 23 of 1,877
fields where repeated tests identified background-like patches. Uncertain labels remained. Affected well
visits were regrouped. The day-three multicell medians remain 8 and 14 with all labels included.
Only four era 3 passages have both day-one and day-three visits, and the same founders were not followed.
The estimated day-three difference in total cells per field is +23.2, with an approximate interval from
−2.9 to +49.4. The size distribution gives clearer evidence of change than that single total-count contrast.

## Figure 3 · What compression can explain

[Open Figure 3 at full resolution](staging/03_compression_model.png)

**A–B · A proposed mechanism.** The example follows a simulated founder to 22 cells over 96 hours.
Grey marks recovery after transfer and colour indicates the speed of progression through the cell cycle.
An isolated cell’s target footprint grows from 825 to 1,650 square pixels before division. Neighbours
restrict how much of that footprint it can occupy. Losing 17.5% of the target area halves progression.
Losing 35% pauses it until space returns. These thresholds are model assumptions.

The simulation starts with 4.5 cells per field on average, a mean recovery period of 12 hours and a free
cycle centred on 13.5 hours. It estimates the age at first imaging as 60% of the gap between the old culture’s
last image and the new culture’s first image. This clock differs from Figure 2’s colony-informed estimate.
The staged model has no detachment or death. The later attachment simulations described in the
[daily log](../WORKLOG.md) are a separate exploratory extension.

**C–E · Predictions across days.** Compare measured counts, mean projected area and neighbours per cell with
the compression model and an independently refitted constant-cycle control. Success on counts alone could
hide errors in size or packing. Both models overshoot at day 6, when only three passages contribute.
The observed mean is about 107 cells per field, compared with 256 under compression and 444 under constant
cycling. The observed error bars come from resampling passages.

**F · Does growth slow within individual cultures?** In 92 cultures with at least two eligible intervals
of 12 hours or longer, measured growth fell from 1.58 to 0.92 doublings per day. Compression predicts a
decline of 0.26 against the observed 0.66. The constant-cycle control predicts a slight rise. Compression
therefore captures about 40% of the observed slowdown. This comparison concerns growth within a passage.
It does not by itself explain why the ranking of eras changes.

**G–H · What was already present in the first image?** G contrasts a retained 34-label group at A3 with
an apparent 86-label group at A28 that followed background texture. Under the model’s minimum cycle time,
even a founder dividing immediately could produce at most eight cells in the available time at A3.
Several founders, grouping errors or timing errors could explain the discrepancy. A retrospective review
removed 22 affected fields through A53 and refitted the models. The fraction of cells in groups of 17 or
more at first imaging through A48 fell from about 24% to 9.6%. Starting with dispersed single cells still
predicts only 0.05% in that bin.

**I–J · Would transferring clusters fix this?** At the same average initial cell density, fitting the whole
group-size distribution suggests 8.45% of starting units contain four cells. Targeting just the largest groups
suggests 0.80% of starting units contain 16 cells. These are alternative models. The second raises the
predicted share of cells in groups of 17 or more to 7.16%, but both worsen the joint prediction of count,
area and packing. On nine reserved passages, the error is 0.436 for dispersed cells under compression,
0.439 for constant cycling, 0.454 for the 16-cell mixture and 0.468 for the four-cell mixture. Lower is
better. The near tie between the first two models tempers the mechanistic appeal of panel F.

## Figure 4 · Can whole-genome doubling explain the size divergence?

[Open Figure 4 at full resolution](staging/04_wgd_model_comparison.png)

**A · Four possible histories.** The cartoons show three division outcomes. The fourth model changes
the size assigned to every cell over successive passages. All start with ordinary cells and share the
transfer density and clock from the compression model. The probabilities below are fitted model settings.
The analysis assigns no individual cell a genome state on the basis of its measured area.

| Model | What happens at an ordinary division attempt? | What persists? |
| --- | --- | --- |
| Fixed size | Two ordinary daughters form. | The birth-area rule stays constant. |
| Whole-genome doubling (WGD) | In 0.30% of attempts, a failed division leaves one viable large cell. | Its descendants inherit twice the ordinary birth area. |
| Heritable size change | In 0.36% of attempts, both daughters survive and one grows into the large state. | Its descendants inherit the same large birth area without losing a daughter at the initial event. |
| Gradual trend | Division proceeds normally. | The shared birth area increases from 675 to 925 square pixels between A1 and A53. |

**B · How a large-cell fraction can build up.** Each ordinary division creates another chance of entering
the large state. Once large, descendants stay large. The next passage samples the previous harvest’s
composition separately for each lineage. The state can therefore become common through repeated production
and inheritance even when its carriers have little competitive advantage. Both inherited-state fits also
allow large cells to move twice as fast. Neither assigns r2 special rules. The fitted scenario gives a
median WGD fraction of 42.1% at A53 across 240 simulated histories. This is a prediction inside that
scenario. Its numerical similarity to the reporter weight in Figure 1L does not validate either estimate.

**C–D · Means and distributions answer different questions.** C compares first-follow-up mean areas
with the simulated WGD mean and central 90% range. Figure 1A uses medians. At A49–53, the observed
means are 888, 1,242 and 1,072 square pixels for r1, r2 and r3. D compares the full late r2 area
distribution with each model. The WGD and inherited-size curves nearly coincide despite their different
division outcomes. A good match to the pooled distribution need not predict which lineage will diverge.

**E–F · Prediction on reserved passages.** The models were fitted on 36 passages through A48. Nine
interleaved passages and A49–53 were reserved for the main comparison. The scores give equal weight to
errors in cell count, local packing and the distribution of individual cell areas. The last term compares
corresponding quantiles on a log2 scale. Figure 3J used mean area, so compare scores within each figure.

| Model | All 14 reserved passages | A49–53 across lineages | A49–53 in r2 |
| --- | ---: | ---: | ---: |
| Fixed size | 0.4418 | 0.4227 | 0.4601 |
| WGD | 0.4359 | 0.4185 | 0.4104 |
| Heritable size change | 0.4349 | 0.4157 | 0.4148 |
| Gradual trend | 0.4332 | 0.4127 | 0.4077 |

Lower error is better. WGD reduces overall error by about 1.3% relative to fixed size, mainly through
the area term. Both alternatives that change size score at least as well overall. F subtracts each
alternative’s error from the WGD error. All three 95% passage-resampling intervals cross zero. These are
internal comparisons of fixed fits on repeatedly sampled lineages. They omit model-search uncertainty.
Scoring A54–55 under the same seeding assumption increases all four errors substantially without changing
their order.

**G · The unresolved count discrepancy.** At first follow-up in A49–53, r2 averaged 136 cells per
field. All four models predict only 88–89. WGD predicts 1,117 square pixels per cell against the observed
1,242. The final column scores all late r2 visits, whereas the displayed counts, areas and neighbour
numbers refer to first follow-up. Improving the size distribution leaves a substantial shortfall in cell
abundance.

**H · Can one lineage pull away and stay ahead?** The observed r2 mean exceeds the average of the other
two lineages by about 262 square pixels across A49–53. It also leads at all five visits. For each simulated
triplet, the analysis selects its largest lineage and applies the same comparison. With 999 founders per
transfer on average, only one of 80 WGD triplets meets both criteria. With 99 founders, 38 of 80 do.
The inherited-size alternative gives one and 37 respectively. A smaller founding population lets chance
differences persist. The actual number of effective founders is uncertain, and this result is highly
sensitive to it.

## Where the figures leave the question

The early lead and subsequent reversal in photographed cell counts are the pattern to explain. Several
observations narrow the question. Early fields contain more small multicell groups. By day 3, later fields
have fewer small groups and a larger median group size. Harvest readings also tend to increase with passage
after adjusting for time. The photographs do not identify the starting number of viable founders, their
attachment history or how many divisions each completed.

Figure 3 shows how crowding could slow expansion within a culture. Figure 4 shows that several mechanisms
can change cell size while leaving similar prediction errors. Neither figure directly tests whether
early- and late-era cells differ in their probability of establishing after transfer. The central distinction
is between **how many groups get started** and **how much the groups that establish subsequently grow**.
