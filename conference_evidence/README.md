# Conference scientific evidence

Companion evidence for **Electrically Critical Line Outages Invisible to Eccentricity-Based Spectral Screening** (unpublished manuscript prepared for SMARTCOM 2027). This directory contains scientific visuals and data only, not a manuscript or submission record.

The original MATPOWER and PGLib cohorts remain distinct. In the former, 269 of 784 physical branch outages show positive DC redistribution with unchanged VELE and mean eccentricity (numerical threshold 1e-12). In the latter, 532 single-circuit outages and four intact states are evaluated separately; 13 connected stressed IEEE118 outages have positive necessary capacity-cut lower bounds and four preserve every labeled eccentricity despite removing a genuine simple-graph edge. Positive bounds certify a necessary post-outage consequence under source-rated assumptions; zero bounds do not certify AC feasibility. No AC optimality, exact incremental shortfall, or outage probability is asserted.

## Scientific figure gallery

### Figure 1

![Fig1 Exact Invariance](figures/Fig1_Exact_Invariance.svg)

### Figure 2

![Fig2 Assessment Framework](figures/Fig2_Assessment_Framework.svg)

### Figure 3

![Fig3 Physical Cut](figures/Fig3_Physical_Cut.svg)

### Figure 4

![Fig4 Certified Outages](figures/Fig4_Certified_Outages.svg)

### Figure 5

![Fig5 DC Disagreement and Recall](figures/Fig5_DC_Disagreement_and_Recall.svg)


## Reproduction

The [784 physical-outage evidence rows](dc_outages.csv) and [six-case summary](dc_screening_summary.csv) preserve existing MATPOWER outputs and their inspection-budget results. Source-rated cut partitions and all 13 witnesses remain in [the certified-cut module](../certified_cut_v2/README.md).

Install Python 3.11, NumPy, NetworkX, Matplotlib and Pillow. From the repository root:

```bash
python -m pip install -r certified_cut_v2/requirements.txt
python -m pip install matplotlib pillow
python certified_cut_v2/fetch_pglib_v23_07_sources.py
python conference_evidence/generate_figures.py
```

The generator verifies the toy-graph spectrum, physical cut boundary, 13 certificate records and six-system fractional-tie screening results. It writes PNG, SVG and PDF into a local generated directory. Source hashes remain pinned by the existing PGLib downloader. The published SVGs are the manuscript-aligned vector graphics. Historical releases v1.0.0-submission, v2.0.0 and v2.1.0-review-freeze remain unchanged.
