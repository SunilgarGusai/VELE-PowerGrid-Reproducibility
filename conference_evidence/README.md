# Conference scientific evidence

Companion evidence for **Spectral Blind Spots in Power Grids: Eccentricity Invariance and Certified Electrical Consequences** (ten-page unpublished manuscript prepared for APME 2026, Track 2: Computational and Applied Mathematics). The compact paper retains gallery Figures 1–3 (exact invariance example, assessment framework and physical cut certificate), three consolidated tables and twelve references. Gallery Figures 4–5 and the full statistical tables remain supporting reproducibility material. The earlier longer SMARTCOM draft used the same evidence. This directory contains scientific visuals and data only, not a manuscript or submission record.

The original MATPOWER and PGLib cohorts remain distinct. In the former, 269 of 784 physical branch outages show positive DC redistribution with unchanged VELE and mean eccentricity (numerical threshold 1e-12). In the latter, 532 single-circuit outages and four intact states are evaluated separately; 13 connected stressed IEEE118 outages have positive necessary capacity-cut lower bounds and four preserve every labeled eccentricity despite removing a genuine simple-graph edge. Positive bounds certify a necessary post-outage consequence under source-rated assumptions; zero bounds do not certify AC feasibility. No AC optimality, exact incremental shortfall, or outage probability is asserted.

## Manuscript authors

1. **Sunilgar L. Gusai** — corresponding author
2. **Manoharsinh R. Jadeja**
3. **Vinodray J. Kaneria**

## Manuscript-aligned evidence

| Analysis | Verified value |
|---|---:|
| Physical MATPOWER branch outages | 784 |
| Zero-response outages with positive DC redistribution | 269 (34.3%) |
| Of these: surviving parallel circuit / genuine simple-edge loss | 22 / 247 |
| Residual disconnection events | 114 |
| Secondary surviving-load shedding proxy events | 47 |
| PGLib physical outages / intact conditions | 532 / 4 |
| Connected positive certificates in stressed IEEE118 | 13 |
| Exact nonparallel zero-response witnesses | 4 |

The 269 historical nonresponse cases all have connected residual graphs. The historical event-level context identifies the physical endpoints, circuit multiplicity, simple-edge removal, disconnection, secondary shedding and DC RATE_A diagnostics. The 247 count concerns the historical numerical zero-response threshold; the four PGLib witnesses additionally have independently reconstructed exact labeled eccentricity vectors and necessary curtailment certificates.

| Result | Source |
|---|---|
| Benchmark and branch-outage outcome census | [Branch summary](../stages/07_branch_outage_validation/outputs/branch_n1_network_summary.csv) |
| Flow correlations and adjusted permutation values | [Correlation table](../stages/07_branch_outage_validation/outputs/branch_n1_vele_correlations.csv) |
| Event discrimination | [ROC-AUC table](../stages/07_branch_outage_validation/outputs/branch_n1_vele_event_auc.csv) |
| Dispatch sensitivity | [Sensitivity table](../stages/07_branch_outage_validation/outputs/branch_n1_redispatch_sensitivity_summary.csv) |
| Event-level structural and DC data | [Scores and redistribution](dc_outages.csv), [physical and consequence context](dc_outage_context.csv), [provenance](dc_context_provenance.json) |
| Source-rated capacity bounds and witnesses | [Certified-cut module](../certified_cut_v2/README.md) |

Run `python conference_evidence/verify_branch_evidence.py` from the repository root to reproduce all six flow correlations, permutation and FDR values, eligible event ROC-AUCs, and branch-census invariants from the archived 784 rows. This statistical replay does not rerun power-flow simulations. The separate PGLib workflow reconstructs the electrical bounds.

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
python conference_evidence/verify_branch_evidence.py
```

The generator verifies the toy-graph spectrum, physical cut boundary, 13 certificate records and six-system fractional-tie screening results. It writes PNG, SVG and PDF into a local generated directory. Source hashes remain pinned by the existing PGLib downloader. The published SVGs are the manuscript-aligned vector graphics. Historical releases v1.0.0-submission, v2.0.0 and v2.1.0-review-freeze remain unchanged.
