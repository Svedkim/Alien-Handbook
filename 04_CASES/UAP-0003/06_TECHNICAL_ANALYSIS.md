# What can be recomputed · L1

Run `python -B recheck.py` here with Python 3.10 or newer. [Input arrays and arithmetic](recheck.py) use published numbers. The checks cannot reconstruct raw spectra, mass corrections, sample preparation or custody. Source codes follow [the key](02_SOURCES.md).

## Purity, sample by sample

**Sample 1.** A spectrum dominated by magnesium is evidence for identity. The analyst's caution, the bulletin's one reported fragment and the omitted quantitative step leave absolute purity unmeasured (90–91). Hydroxide in cracks (92) makes the distinction between a selected metal chip and the whole piece important.

**Colorado chip.** C and Q give the same activation results. Extreme errors are not standard deviations. The six detected amounts total 1,230.3 ppm. If all came from the measured chip and are on the same mass basis, the nominal Mg ceiling is 100 − 1,230.3/10,000 = **99.87697%**. Setting every detection to its stated low extreme still leaves 994.3 ppm, or at most 99.90057% Mg. Unmeasured constituents can lower this ceiling. Dow's comparison material has 18.7 ppm across its own detections. Panel limits differ. This comparison cannot measure Sample 1.

**Same stock?** The laser results are for two investigator-coded specimens. Measurements at different depths and by different instruments are not exchangeable. The following is an exploratory check on pooling.

| Test | Sr ppm | Ba ppm | Zn ppm | Zn/Sr |
|---|---:|---:|---:|---:|
| Colorado activation | 500 | 160 | 500 | 1.000 |
| 1997 SU-Ia | 916 | 301 | 27.8 | 0.03035 |
| 1997 SU-H | 568 | 248 | 17.5 | 0.03081 |

Even taking the extremes for Colorado gives 0.67–1.50. Its central ratio is about 33 times the later pair. The two laser ratios are close despite differing absolute concentrations. This suggests a useful test for a common stock or method effect. It cannot establish substitution. J's generalization below 100 ppm Zn omits its own 500 ppm Colorado entry. Including the reported calcium makes just these four elements total 5,844.8 and 4,063.5 ppm respectively. A universal 99.88% purity requires choices about exclusions and sampling depth that the figure alone cannot justify.

## The period test

500 ppm Sr is 0.05% by mass. The 1940 Dow patent includes that proportion, but also requires at least 0.1% Mn, or 1,000 ppm. The chip's 35 ± 5 ppm Mn is far below even at 40 ppm. The patent establishes knowledge of alloying with Sr. It fails as an exact recipe match. Separately, Craig's report places a nominal Sr match below the lower end of the range given for experimental batches. A separate experiment, a rounded range or a reporting error could reconcile the text. The original ledger matters.

The microprobe report rules out neither fine precipitates nor grain-scale heterogeneity. Its observation of no resolved concentrated patches is weaker than perfect uniformity. Elongated grains can survive from ordinary solidification. A casting itself can be a manufactured part. No measured grain profile assigns its function or production site.

## Density

F's reported Sample 1 ratio 1.866 is 7.18% above 1.741. In an ideal two-component mixture with additive volumes, 1/ρ = (1−w)/ρ₀ + w/ρᵢ. Even taking the inclusion density to infinity requires a mass fraction of at least 1−1.741/1.866 = **6.70%**. A trace by mass cannot explain the full excess in that model. This bound assumes the weighing and reference are accurate. It neither proves inclusions nor transfers the issue to another specimen. The reported 1.7513 flotation result is a different comparison. Repeating a weighing on one chip preserves a common systematic error.

## Isotopes

C reports agreement for Mg-26. J cites 14.3 ± 0.7% and a later proposed 23.1% correction involving the sample weight. The latter two figures are transmitted claims. Without original masses, counts, standards and corrections we cannot select a result. None indicates near-pure Mg-26. S separately reports near-ordinary comparisons in 1976 and 1986 and a SIMS trend compatible with fractionation. No one-to-one assignment to Sample 1 is warranted.

J Table 1 recalculates SU-H from an earlier figure. Tables 2 and 4 describe the same Austin result. The later laboratories tested the same preparation from 5.70 mg of metal. The stated 50 angstrom removal plan corresponds to only 5 nm and does not demonstrate removal of deeper contamination.

| Mg atom % | 24 | 25 | 26 | Sum |
|---|---:|---:|---:|---:|
| J nominal | 78.99 | 10.00 | 11.01 | 100.00 |
| SU-H, J recalculation | 79.25 | 9.81 | 10.99 | 100.05 |
| Austin | 79.31 | 10.10 | 10.58 | 99.99 |
| Cleveland | 79.28 | 9.94 | 10.85 | 100.07 |

A normalized triplet rounded independently to 0.01 percentage point can miss 100 by at most 0.015. SU-H and Cleveland exceed that bound. Independently estimated or unnormalized abundances, averaging conventions or transcription could explain it. Do not silently rescale the data or interpret these totals as physical anomalies.

Both modern Mg-24 point estimates exceed the CIAAW normal range. Cleveland's printed 95% interval 79.16–79.40% does not overlap 78.88–79.05%. Its Mg-25 interval overlaps the reference, and its Mg-26 interval overlaps at 10.96–11.00%. Reference ranges describe material variation, not instrument accuracy. Austin lacks a reported standard deviation. Relative to J nominal, Cleveland's 25/24 and 26/24 ratios shift by −9.64 and −18.14 per thousand. Austin gives +5.92 and −42.93. The Cleveland pattern is compatible with mass-dependent fractionation or analytical bias. Shared denominators and shared solutions prevent treating these as independent origin tests.

For Sr-84, Austin and Cleveland lie on opposite sides of nominal 0.56% at 0.74% and 0.53%. The four listed Zn abundances total 100.00% and 99.06%. CIAAW includes a fifth isotope, Zn-70. The denominator must be checked before interpreting small differences. No reproduced isotopic departure here selects a non-human manufacturer. The shared Mg-24 excess remains worth checking with independent preparations, known standards and complete uncertainty records.

## Checks following challenge

- The 1958 reporting limit of 1,200 ppm for Sr would not resolve 500 ppm. The 1961 account for No. 2 gives **30 ppm each** for Sr and Ba, a further warning against applying one formula across the collection. In the two 1997 laser results, excluding calcium still leaves Sr + Ba + Zn of 1,244.8 and 833.5 ppm. C and Q disagree over the comparison material's chromium uncertainty (0.12 versus 1.2 ppm). The central 5.9 ppm is used only in the comparator total.
- The disputed activation weight concerns the Mg-26 interpretation. Whether it also affects the impurity values is unknown. As a sensitivity exercise only, multiply all Colorado amounts by 23.1/14.3 or its reciprocal. Across both directions the minimum total remains at least 615.5 ppm and maximum Mn at most 64.7 ppm. The 99.99% and exact patent claims still fail under this common scaling. An element-specific error would require separate investigation.
- Rescaling the Cleveland triplet proportionally to 100% would give Mg-24 of 79.225%, still high against the cited reference. That exercise cannot remove an instrumental bias or reconstruct a confidence interval.
