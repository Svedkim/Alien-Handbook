# Chapter 9 · Forensic SETI methods and critical review

[The Hunt for Alien Technology](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md) · 27 December 2026 · [Review dates](../07_EDITION_HISTORY/README.md#dates-and-scope) · [Project instructions](../00_GOVERNANCE/Project-Instructions.md) · [Evidence standard](../01_HANDBOOK/07-Evidence-Tiers.md#recording-a-finding)

The first ten ideas come from the earlier *Alien Handbook*, §9.4. We kept the questions that can be tested and removed the assumptions about a particular civilisation, propulsion system or preferred location. C11–C15 extend the list. The identifiers are a cross-reference to the discussion. They carry no grades.

This chapter reviews published work and develops proposed tests. We checked the calculations below. We did not train a classifier, search a new set of observations or run a blind recovery trial. The examples of an ancient transistor array and deliberate orbital corrections are hypothetical.

## Where the fifteen ideas appear

| ID | Search or test | What would change the assessment? |
| --- | --- | --- |
| C1 | [Boron-rich dust and other particles](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#a-machine-in-the-sample-jar) | Check intact structure, isotopes, preparation blanks and industrial material. Diamond polishing paste can add boron. No particular fuel is assumed. |
| C2 | [Solar gravitational lens relays](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#on-the-far-side-of-the-sun-from-alpha-centauri) | A source on the predicted line should show consistent parallax and frequency drift. A beam missing Earth is outside the test. |
| C3 | [Waste heat and cold radiators](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#where-the-heat-goes) | Use an orbit, size and absorbed power to predict the thermal spectrum across time. Test background confusion and stored heat. |
| C4 | [Anomalous acceleration](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#an-asteroid-that-will-not-keep-to-its-orbit) | Compare advance predictions of active control and plausible passive forces. A residual alone does not establish thrust. |
| C5 | [Technofossils in lunar and asteroid material](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#a-buried-surface-with-two-dates) | Independent evidence of manufacture and secure prehuman emplacement would matter together. A returned grain also needs a contamination history. |
| C6 | [Repeated glints](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#a-row-of-flashes) | Test an orbit on a later pass. Check human satellites and the uncertainty of their predicted positions. |
| C7 | [Stellar occultations](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#when-the-star-goes-out) | Several stations can constrain shape. Estimate recovery separately by distance, size, speed and stellar angular diameter. |
| C8 | [Cosmogenic isotope spikes](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#a-burst-preserved-in-ice) | Test the incident particle spectrum with independent isotope records. A poor solar fit alone tells us little about engineering. |
| C9 | [Pulsars, repeating bursts and variable stars](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#a-pulse-arriving-on-time) | Compare a prediction on unseen data with ordinary source behaviour. Check the direction independently. A remote transmission would leave local visitation open. |
| C10 | [Outer Solar System coverage](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#the-long-view-from-the-outer-solar-system) | A choice of search region. Measure coverage for specified orbits and brightnesses. We have no evidence that builders would prefer this region. |
| C11 | [Lunar surface imaging](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#taking-the-names-off-the-moon) | Hide whole sites and repeat views. Match the geology and illumination. Count sites found and false alarms per unit area. |
| C12 | [Spectra of manufactured surfaces](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#a-polymer-in-the-spectrum) | Compare the full spectrum at multiple angles with natural materials and hardware withheld by design family. Check launch histories separately. |
| C13 | [Active radar](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#a-place-to-wait) | Test future passes using distance and radial speed. Knowledge of Chandrayaan-1’s polar orbit made its recovery a directed search. |
| C14 | [Artificial illumination](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#does-the-light-fade-with-distance) | Separate the two distances. Seek a steady component across a real change in solar illumination, allowing for rotation, activity and phase. |
| C15 | [Rejected observations and recovery tests](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#what-the-survey-threw-away) | Measure losses at successive stages, including the cost of additional false alarms. A catalogue alone cannot reveal what never entered it. |

## Lunar images

The source check on 28 December 2026 distinguished new views from new sites. [Figures 10–11 in Pinault et al.](https://www.nature.com/articles/s44453-025-00020-x.pdf#page=8) show tests on fresh views of a site represented in the Apollo training set and images of an unfamiliar craft, Luna 16. The team knew where to look for both. These examples leave open how often a search over a large area would miss a machine or flag ordinary terrain.

## Numerical checks

**Radar and illumination.** The numerical factors of sixteen have related causes. For distant compact radar targets of constant cross-section, transmitter and receiver distances each contribute an inverse square. With both ranges doubled, received power falls to 1/16. For reflected sunlight the factors are the heliocentric distance and the observer distance. A steady emitter retains only the observer factor. For fixed scattering geometry, a 1% increase in heliocentric distance gives a decrease of 1 − 1/1.01² = 1.9704% in the distance-corrected reflected component. If a steady lamp supplies 1% of the initial flux, the reflected fraction is 0.99. The combined light then dims by 0.99 × 1.9704% ≈ 1.9507%. The difference is 0.0197 percentage points, or 197 parts per million of the initial flux.

**Heat.** The table counts every emitting face. For an ideal emitter radiating 10⁶ W into cold space, area equals 10⁶/(σT⁴), with σ = 5.670374419 × 10⁻⁸ W m⁻² K⁻⁴. At 300 and 150 K the areas round to 2,180 and 34,800 m². Dividing 2,897.77 micrometre kelvin by temperature gives the peaks per unit wavelength. These are illustrative calculations. A flux limit requires distance, orientation, spectral response and exposure information.

### The megawatt at 40 AU

For the [illustrative radiator](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#where-the-heat-goes), take an isotropic blackbody of luminosity *L* = 10⁶ W at observer distance *d* = 40 × 149,597,870,700 m. For total area $A=L/(\sigma T^4)$, the spectral luminosity is $A\pi B_\nu$ and the received flux density is $F_\nu=A B_\nu/(4d^2)$. Here $B_\nu=(2h\nu^3/c^2)/[\exp(h\nu/(kT))-1]$ at $\nu=c/\lambda$. One nanojansky is 10⁻³⁵ W m⁻² Hz⁻¹.

| Temperature | Wavelength | Flux density | WISE 5σ reference | Reference divided by model flux |
| --- | --- | ---: | ---: | ---: |
| 300 K | 12 µm | 6.54 nJy | 0.86 mJy | ≈ 131,000 |
| 150 K | 22 µm | 11.75 nJy | 5.4 mJy | ≈ 460,000 |

The reference values come from the **External Check** column of [IPAC’s WISE All-Sky supplement, Table 1](https://irsa.ipac.caltech.edu/data/WISE/docs/release/All-Sky/expsup/sec6_3a.html). The external checks used 2MASS stars with 11 exposures for W3 and Spitzer data in the COSMOS field for W4. Sensitivity varies across the sky. One millijansky equals 10⁶ nJy. The chapter rounds the ratios to two significant figures. These are monochromatic estimates against point-source benchmarks. A moving-source recovery test would need the band response, exposure times, sky background, apparent motion and selection rules. No population limit follows.

### Tracks and recovery tests

**Glints and shadows.** [Karpov and Peloton](https://arxiv.org/pdf/2202.05719), Table 1 and §§2.1–2.2, count 6,450 short tracks. The 308 catalogue entries include debris. Only nine were marked operational. Subtracting the 3,841 associations leaves 2,609 tracks. A satellite can appear repeatedly. Appendix A1 and Figure A1 compare estimated orbits for the matched tracks with catalogue elements. Revising the flash times left substantial discrepancies. The lower match rate on longer arcs (§2.1) concerns identifying a catalogue counterpart. Among matched tracks, well-sampled tracks or those spanning more than a degree generally gave better orbit estimates (Appendix A2). The example concerns one procedure applied to individual exposures. It leaves open what several independently timed passes could establish. [Nir et al.](https://arxiv.org/abs/2303.12020), Figure 4, use simulated dips in observed light curves. The 10% and 50% values are approximate raw recovery fractions at the stated radii. Weighting by the observed velocity distribution gave lower efficiencies.

**Two kinds of survey loss.** [Markwardt et al.](https://arxiv.org/abs/2001.08229), §§2, 3.2.5, 5.3 and 6, used about one hour on 16 June 2018. That brief span supports a cut on apparent speed but cannot establish an orbit. The authors report 886 simulated objects falling in the images out of 3,726 in the trailing L5 region, or 23.8%. Their 4.3% uses all 20,555 in the wider model. About half of the 886 passed. The seven speed exclusions were already among the misses. They explain only a small part of the loss.

[Margot et al.](https://arxiv.org/pdf/2308.02712), §§3.7 and 4.2 and Table 2, inserted linearly drifting signals into recorded voltages. They targeted a recovered signal-to-noise ratio near 20 and omitted the receiver’s blocked band. The last row below is our subtraction of the first two rows.

| Frequency selection | Inserted | Recovered | Missed | Recovery |
| --- | ---: | ---: | ---: | ---: |
| All tested | 10,000 | 9,400 | 600 | 94.0% |
| Outside regions of dense interference | 6,807 | 6,716 | 91 | 98.7% |
| Within those regions | 3,193 | 2,684 | 509 | 84.1% |

The excluded regions contained 31.93% of insertions and 84.83% of misses. Matching frequency and drift tests detection. Attribution, equipment coverage and the observability of signals outside the simulated family are separate questions.

## Search limits checked on 28 December 2026

- **A clean collector can still intercept human material.** [Lee et al.](https://ntrs.nasa.gov/citations/20140010821) measured atomic boron in a thruster plume. [Murphy et al.](https://repository.library.noaa.gov/view/noaa/58476) measured re-entry metals in stratospheric aerosols. Neither result identifies the origin of an intact ceramic grain. Compare with material already in the air as well as contamination from the instrument.
- **Preservation depends on the material.** [Fagents et al.](https://doi.org/10.1016/j.icarus.2009.11.033) modelled heating and the retention of implanted volatiles. Survival of an engineered structure would require material-specific evidence under the relevant temperature and burial history.
- **What a successful recovery establishes.** The [closing example](../01_HANDBOOK/09-The-Hunt-for-Alien-Technology.md#what-could-we-actually-exclude) separates recording an object, recognising manufacture and establishing a maker. Withholding lander locations tests the first two steps. An apparent absence constrains similar exposed hardware only where recovery was demonstrated at the stated follow-up budget. A claim of non-human origin would need its own positive evidence.

Three further AI readers separately checked the revised prose, the primary sources and the calculations. Their comments led to the distinction between matching and orbit fitting, the comparison of exposed and buried machines of equal size, and the identification of the two WISE reference samples.

## Critical review

Three AI readers independently examined the literature and the manuscript. A fourth read the revised chapter for coherence, scientific limits and consistency with Chapters 7–8. This was an internal editorial review. The following objections changed the text or the interpretation.

| Objection | Resolution |
| --- | --- |
| A lunar anomaly score could be mistaken for a discovery rate. | [Kelahan et al.](https://arxiv.org/abs/2608.09350), §3, report average precision 3.02 times their random baseline on the evaluated patches. The proposed blind test separates sites from exposures. One false call in 10,000 background patches gives about 100 in a million. The assumed error rate is illustrative. |
| The short account in Chapter 8 could suggest identical Centaur spectra. | [Battle et al.](https://iopscience.iop.org/article/10.3847/PSJ/ad3078), Table 2 and Figure 8, distinguish the three bands compared with laboratory polymer from the close match near 2.3 micrometres on the other rocket. That band had depth 6.3% on 2020 SO. [Takir et al.](https://bpb-us-e2.wpmucdn.com/sites.wustl.edu/dist/4/1621/files/2018/09/2013_Published_Takir_al2013_MAPS-24z7q50.pdf#page=9), Table 5a, report a much weaker band near 2.31 micrometres in meteorite QUE 97990 at 0.46%. Proximity in wavelength alone is insufficient. |
| A grain could be artificial and genuinely collected at an asteroid. | [JAXA](https://www.hayabusa2.jaxa.jp/en/topics/20201225_samples/) proposed the sampling horn as a source. The account was provisional. [OSIRIS-REx witness plates](https://science.gsfc.nasa.gov/sed/content/uploadFiles/publication_files/Dworkin_s11214-026-01347-x.pdf#page=190) help test the spacecraft’s contribution. In a lunar section, bounding flows date incorporation into the layer. Reworked material may be much older. |
| Comparing control with gravity alone would favour a machine by construction. | Include thermal recoil, radiation pressure and gas loss. The difficulty with 2003 RM concerns one model of seasonal outgassing. Other release patterns remain possible. |
| A search at the Sun’s edge would test the Alpha Centauri relay. | [Tusay et al.](https://arxiv.org/pdf/2206.14807), Figures 1 and 3, distinguish the bent rays as seen from the relay from the direction in which we would see the relay from Earth. |
| An apparent clock might be assigned to the wrong object. | The [2026 CHIME/FRB retraction](https://www.nature.com/articles/s41586-026-10799-8) is an instrumental example. It concerns the interpretation of FRB 20191221A. No technological claim was made in the original report. |
| A blind test on human spacecraft could imply a measured chance of finding visitors. | Report recovery for the tested range of sizes, brightnesses, motions, backgrounds and inspection budgets. Characterise false referrals at the same threshold. The likelihood of extraterrestrial visitation remains unmeasured. |
