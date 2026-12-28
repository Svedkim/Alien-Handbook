# 10 · Searching the Archives

Research cutoff 27 December 2026 · Satellite identifications checked 28 December 2026 · [Contents](../README.md#chapters)

A radio telescope in Western Australia picked up the Hubble Space Telescope three times on the night of 14 December 2016. What reached the telescope was the echo of an FM radio broadcast from Earth.

Steve Prabu and his colleagues found the echoes in twenty hours of observations in the archive of the Murchison Widefield Array. On four nights the array had been looking straight up as the sky passed overhead. The team made radio images two seconds apart and subtracted each from the next. Steady sources tended to disappear. A moving reflector could leave a bright spot where it had just arrived and a dark one where it had just been.

To find out what had made those changes, the observers laid the predicted paths of satellites over maps of the detections. They looked for agreement in both position and time at several points along a path.

They matched detections to **74 distinct objects** in low Earth orbit, including 15 pieces of rocket debris. Two small satellites gave themselves away through their own transmissions. The team attributed the rest to reflected broadcasts (Prabu et al., 2020).

[Chapter 9](09-The-Hunt-for-Alien-Technology.md#where-to-begin) ended by asking whether we could find a spacecraft without knowing where to look. Here is a partial answer. **The software found the echo without an orbit. The observers used an orbit to recognise Hubble.** How far could they have got if no one had ever seen the object before?

## What the telescope kept

An archive can preserve several versions of the same night. A catalogue might give us the position and brightness of a star. An image can show a neighbour close enough to have contributed some of that light. An exposure log gives us the times the shutter opened and closed. With an orbit we can check whether a satellite crossed the field in that interval.

The public archive of the Two Micron All Sky Survey, or 2MASS, offers a particularly useful choice. Alongside the infrared images and catalogues are tables of measurements the survey rejected. Some are bright, reliable detections. Where two strips of sky overlap, the catalogue needs only one entry for a star. An astronomer interested in a change between the two exposures might want precisely the measurement that went into the reject table (IPAC, 2MASS Explanatory Supplement).

In radio astronomy a similar choice concerns time. The [Breakthrough Listen archive](https://breakthroughinitiatives.org/opendatasearch) holds measurements that can be displayed as *spectrograms*. One axis gives time, the other frequency. The brightness of each point represents the strength of the signal. The project produces versions with different resolutions and keeps the underlying voltage recordings for some targets (Lebofsky et al., 2019).

A radio tone that changes frequency draws a sloping line. If each row averages several seconds of data, a rapidly drifting tone can spread across several frequency channels and look weaker in each. Recovering the detail may require the original recording.

## Four frames a second

One of the last steps in a search using artificial intelligence was to make a film. Peter Ma and colleagues assembled plots of 20,515 radio events for viewing at four frames a second.

The team had returned to Green Bank Telescope observations of 820 nearby stars. In each sequence the telescope visited a target three times, alternating with three observations in other directions. The team was looking for a narrow signal that drifted steadily in frequency and appeared on all three visits to the target. A transmitter near the telescope might also be audible when the dish turned away.

The researchers added simulated signals to real backgrounds. A neural network learnt to describe each pattern with a short list of numbers. A collection of decision trees, called a *random forest*, used those numbers to vote on whether the pattern resembled a signal from the target. Human reviewers watching the film picked out eight promising signals in the directions of five stars (Ma et al., 2023).

One of the eight, **MLc7**, scored **99.9%** in the column headed *Confidence*. Confidence in what? The score reflected how closely the pattern resembled the simulated examples. To estimate the chance that an alien transmitter made that pattern, we would also need to know how often interference can imitate it and how common such transmitters are.

| What the astronomers did | What they learnt |
| --- | --- |
| Pointed Green Bank back at the five stars on 21 May 2022 | Ma’s team found no repeat of the eight signals during those observations. |
| Reanalysed archived power spectra for the first four scans in each six-scan sequence | Jean-Luc Margot and colleagues looked for five of the eight signals, recovered all five and attributed them to interference. |
| Changed how signals were ranked for human inspection | Snir Pardo and colleagues found that none of the eight would have made their shortlist. |

For MLc7 the decisive clue was already in the archive. Margot’s software found the signal when the telescope was pointing **away** from the star. That told the team more about its origin than the silence during the return visit. An intermittent transmitter could easily have been quiet on the second occasion.

For MLc5 the evidence away from the star was weaker. The signal closely resembled MLc4 in the same observation, almost exactly four megahertz away. That suggested a common source of interference.

MLc8 narrowly missed the cut for human review in Pardo’s search. Margot’s team did inspect it. Again, the signal appeared when the dish was turned away.

What about the three Margot’s team left out? Their frequencies changed too fast for the method the team used on the time-averaged spectra. The authors thought they could have recovered them had the original voltage recordings survived. The reanalysis gave no verdict on those three.

## A neighbour in both catalogues

Kevin Luhman found one of the Sun’s nearest neighbours by looking for something missing. In observations from the Wide-field Infrared Survey Explorer (WISE), he selected sources with no 2MASS counterpart within three seconds of arc, a small circle around each position on the sky.

One candidate appeared in WISE observations in January 2010, July 2010 and January 2011. It was moving. Luhman used that motion to work out where to look in earlier years.

There it was on a 1978 infrared photographic plate and a 1992 red plate. Two infrared surveys had recorded it in 1999. One was 2MASS.

The object even had a 2MASS catalogue number. In the intervening years it had moved outside the search circle. In February 2013 a ten-second exposure at Gemini South, taken to get the object into position for spectroscopy, split the point of light into two. The neighbours were a pair of brown dwarfs (Luhman, 2013 and Kniazev et al., 2013).

A search for waste heat faces the reverse problem. Two catalogues can agree on a position while the telescopes have measured light from different objects.

Erik Dennihy and colleagues examined 22 white dwarfs that appeared unusually bright in WISE infrared observations. Warm dust orbiting the stars could have supplied the extra light. The team had already checked ground-based images taken in the near infrared for neighbours. The fields looked clear.

At wavelengths close to those of the WISE measurements, the *Spitzer* Space Telescope could separate sources that WISE had blended. Neighbours accounted for eight of the apparent excesses. The other fourteen excesses survived the check. The fraction applies to this selection of faint candidates. For the [waste-heat searches in Chapter 1](01-Great-Silence.md#stellar-and-galactic-energy-infrared-searches) the useful question is whether the photograph used to check for neighbours could have shown the source of the extra light. A background object bright enough to explain a WISE measurement can be all but invisible at shorter wavelengths.

## A century on glass

Could we watch a structure being built around a distant star? If it gradually blocked more and more starlight over a century, some of the most useful observations might be photographs taken on glass.

Consider Boyajian’s star. Bradley Schaefer obtained 1,338 measurements of its brightness from Harvard photographs taken between 1890 and 1989. He compared the star with twelve others, examined plates by eye as an additional check and reported a long decline. Michael Hippke and colleagues found apparent changes of comparable size in stars used as standards. They questioned whether measurements from successive generations of telescopes and plates shared a sufficiently stable brightness scale. Schaefer and colleagues defended the Harvard result.

Other observatories had photographed the same star. Michael Castelaz and Thurburn Barker reported a slower decline on 835 plates taken at the Maria Mitchell Observatory between 1922 and 1991. On the Sonneberg plates in Germany, covering 1934 to 1995 in two colour bands, Hippke’s team found no comparable trend. Their combined series from the Sternberg Institute in Moscow, reaching back to 1895, was also consistent with constant brightness.

Meanwhile Benjamin Montet and Joshua Simon found that the star really did fade by about 3% over the four years of the *Kepler* observations. They used images of the telescope’s full field, which let them check what nearby stars were doing at the same time. Much of the decline took place in about six months.

Colour gives us a clue to the cause. From 2015 to 2018 Schaefer’s team measured larger changes in blue light than in red, as we would expect from fine dust. Boyajian and colleagues saw the same pattern in [one short dip](01-Great-Silence.md#optical-signals-and-unusual-stellar-dimming).

Those observations tell us something about the material that dimmed the star in those years. They cannot tell us whether two photographic telescopes in service fifty years apart gave the same reading for a constant star. The century-long decline remains disputed.

## The tapes under the stairs

Under a staircase at the Jet Propulsion Laboratory, Slava Turyshev and his colleagues found more than a dozen boxes of magnetic tapes. Turyshev also rescued a machine capable of playing them just before it was thrown away (JPL, 2012).

Radio tracking of Pioneer 10 and 11, heading out through the Solar System, had revealed a small persistent disagreement between their measured motion and the calculated trajectories. The returning radio waves had a slightly different frequency from the one the navigators expected. A small acceleration towards the Sun could account for it. So could a push towards Earth, roughly along each spacecraft’s spin axis. From so far away those directions were hard to tell apart.

The spacecraft had been sending home a second account of their journeys. Their engineering records included power readings and the temperatures of parts of the spacecraft. The investigators combined those readings with the design drawings and the known decay rate of the plutonium in the power generators to reconstruct the escape of heat. A spacecraft that radiates more heat in one direction than another gets a small push the other way.

For Pioneer 10 the team could now approach the same force from two directions. How much recoil did the design and the temperatures predict? How much did the radio tracking require?

The thermal calculation gave about **80%** of the recoil estimated from tracking. It mattered how the coatings on the power generators had aged, because their surfaces governed how readily they radiated heat. Allowing for uncertainty in the coatings and in the tracking, the two estimates agreed within the errors. The researchers found no significant extra acceleration left to explain. They treated Pioneer 11 in less detail (Turyshev et al., 2012).

We knew who built Pioneer, what went into it and how it was supposed to fly. Even then, explaining its motion took records that almost went in the bin. For an unfamiliar object, a tiny discrepancy in its orbit might be easier to measure than the properties of its surface.

## What the filter let through

At Murchison, Prabu’s team wanted to keep terrestrial broadcasts that radio astronomers usually go to some trouble to remove. They ran their search first with the standard interference filter switched off. Then they switched it on.

With the filter on, the team found **3,828 events** the first search had missed.

Their software kept only the brightest event at each instant in each frequency channel. Strong signals could make spurious copies of themselves elsewhere in a radio image, and the rule helped to avoid counting the copies. It also allowed a bright event to hide a fainter one somewhere else in the sky. Whenever the filter removed the winner, the runner-up had a chance.

Some earlier detections disappeared in the process. A single aircraft could account for many events by appearing in several frequency channels.

[Chapter 9](09-The-Hunt-for-Alien-Technology.md#what-the-survey-threw-away) described the value of going back to rejected observations. Here the fainter source could be absent from both the accepted list and the file of rejected entries. It never got that far.

## How many spacecraft did the search miss?

The Hobby–Eberly Telescope Dark Energy Experiment, known as HETDEX, collects spectra to map distant galaxies. A satellite crossing its field can leave a row of detections. To clean up the galaxy map, the team first had to find those rows.

Erin Mentuch Cooper and colleagues used a classifier trained on labelled images. They looked for observations with at least five detections labelled as satellites. People examined the alignments and fitted tracks. The spectra exposed five apparent satellite trails as meteors.

To match the surviving tracks with known orbits, the researchers needed the times of the exposures. The public release stored the start of an observation in steps of 337.5 seconds. A single exposure lasted about 360 seconds. A rounding choice that made little difference to a map of galaxies could put a satellite outside the field.

The team went back to the survey’s internal records of the opening and closing of the shutter. They published those times wherever they could assign a track to a particular exposure. Six streaks could not be assigned.

Of the 527 streaks in the final sample, **475 had a proposed orbital match**. The team found 468 matches using Space-Track records and seven more using a second service, SatChecker.

Would both services pick the same satellite? The team asked SatChecker to identify a random sample of 180 Space-Track matches. Fourteen crossings predated its archive. SatChecker picked the same object in **161 of the 166** remaining cases. The two services disagreed on five.

For each of the 475 proposed matches, the team also checked whether sunlight could reach the satellite as it crossed the field. In five cases the orbit put the satellite in Earth’s full shadow, where it could not have reflected direct sunlight. The researchers took this as a warning that they had matched those streaks to the wrong satellites. The paper does not say whether any of these five were among the five disagreements with SatChecker.

The researchers also combined the spectra of the 52 unmatched streaks. The dark absorption lines of the Sun stood out. Reflected sunlight was a good explanation for the group, though the combined spectrum could hardly identify each member.

So did the search find 90.1% of the satellites that crossed the field? In the [Green Bank test](09-The-Hunt-for-Alien-Technology.md#what-the-survey-threw-away), all 10,000 planted signals counted, even the 600 the UCLA software missed. Here the 90.1% comes from matching 475 of the 527 streaks already found. A survey could miss most crossings and still match nearly every streak it found.

## Back to Hubble

To count missed passes we need an independent list of crossings. Even that list tells us only when there was an opportunity. A satellite can be overhead and reflect very little radio power towards the receiver.

What difference does it make to know the orbit in advance? Prabu’s team went back to the same twenty hours of data. This time they shifted successive images so that a satellite following its predicted path would fall in the same place in each one. Adding the images together could bring a faint echo into view.

Within the array’s main beam the original blind search had found **73 events**. The targeted search picked up **55 previously missed events** there, though it lost some earlier detections (Prabu et al., 2022). One satellite could account for several events. The tally of 74 distinct objects covered the whole survey, including detections outside the main beam.

Hubble’s three passes offered a further test. **Could the first two predict the third?** The team took a published estimate of Hubble’s orbit, adjusted it using the first two passes and predicted where Hubble would appear about a hundred minutes later. On that third pass, the error across the track was less than a tenth of a degree. The error along the track was larger than when the team used just the second pass (Prabu et al., 2023).

In a separate test on another pass, starting with different published orbits from the previous fortnight led to much the same result. The echoes could refine an orbit. Whether observers could have linked the first two passes and predicted the third **without any prior orbit** remains open.

On that same December night, the array also picked up FM echoes from the ionised trails of meteors during the Geminid shower. A broadcast is excellent evidence of technology at the transmitting end. Nature can supply the reflector.

## What the silence in Vela means

The Murchison array also took part in a search for extraterrestrial transmitters. In January 2018 it observed a patch of sky towards the constellation Vela. Chenoa Tremblay and Steven Tingay searched the observations for narrow radio signals. How much of what the telescope recorded could they use?

| In the observing record | In the search |
| --- | --- |
| 30 hours of observations | 17 hours were free of the imaging defects that affected the rest. |
| A band spanning roughly 98 to 128 megahertz | The team could use 64% of the band after accounting for unusable channels and interference. |
| Six planets listed in five stellar systems in March 2020 | No narrow signal at those positions reached the authors’ threshold of five times the noise level in the retained data. |
| More than ten million stars with distance estimates from Gaia in the field | The team used the distance and local noise level at each position to estimate limits on transmitter power. |

A transmitter near a distant star would need far more power directed our way than one near a close neighbour. The authors’ power estimates assumed a signal occupying ten kilohertz. A short burst could fade into the background when the separate observations were combined. The ten million stars shared the same observations, with the same gaps in frequency and time.

The result weighs against a persistent signal strong enough to pass those checks, reaching Earth during the observations in one of the retained channels. Suppose a theory predicts the exact frequency of a beacon. Knowing that 64% of the band was usable leaves us one crucial question. Was that particular channel among them? To reproduce the test we would need the record of which channels survived and the sensitivity there.

As Tremblay and Tingay pointed out, the observations can acquire new uses as the planet catalogues grow. Discover a planet around one of those stars tomorrow and we already have a limit on certain radio transmissions from its direction in January 2018.

None of the searches reviewed here produced positive evidence of extraterrestrial technology. What the same instrument could tell us about human technology depended on the question the astronomers brought to the archive.

In Vela, commercial FM broadcasts spoiled part of the band between 98 and 108 megahertz. In a different set of observations with the same telescope, terrestrial FM broadcasts lit up Hubble.

## References

The [evidence and review notes](../02_EVIDENCE/10-Searching-the-Archives-Review.md) give the passages behind the comparisons, the limits of the spacecraft tests and the changes made after critical review.

**Hubble and the filter.** Prabu et al. (2020), [a blind survey of low Earth orbit with the Murchison Widefield Array](https://doi.org/10.1017/pasa.2020.40), §§3–6, Table 2 and Figures 2, 6 and 7. Prabu et al. (2022), [combining images along predicted paths](https://doi.org/10.1016/j.asr.2022.05.013), [§3.1, footnote 11](https://arxiv.org/pdf/2205.05868#page=5) and Table 1. Prabu et al. (2023), [estimating orbits from radio echoes](https://doi.org/10.1016/j.asr.2023.08.015), §§3 and 4.1, [§4.3, Table 2 and Figures 5–6](https://arxiv.org/pdf/2308.04640#page=9).

**What the telescope kept.** IPAC, [2MASS data access](https://irsa.ipac.caltech.edu/data/2MASS/docs/overview/access.html) and [the survey’s source reject tables](https://irsa.ipac.caltech.edu/data/2MASS/docs/releases/allsky/doc/seca2_2.html), Figure 1. Lebofsky et al. (2019), [Breakthrough Listen data products and archiving](https://arxiv.org/abs/1906.07391).

**The eight signals.** Ma et al. (2023), [deep learning and 820 nearby stars](https://arxiv.org/pdf/2301.12670), Table 1, Figure 5 and pp. 18–19. Margot et al. (2023), [the UCLA search and reanalysis](https://arxiv.org/pdf/2308.02712), §§3.8 and 4.3, Table 3 and Figure 7. Pardo et al. (2025), [anomaly detection in Breakthrough Listen observations](https://arxiv.org/html/2505.03927v1), Table 2 and accompanying discussion.

**Positions and heat.** Luhman (2013), [discovery of a nearby binary](https://arxiv.org/pdf/1303.2401), §§2–3, Table 1 and Figure 1. Kniazev et al. (2013), [spectra of the two components](https://arxiv.org/abs/1303.7171). Dennihy et al. (2020), [infrared excesses and confusion in WISE](https://arxiv.org/abs/2002.01021), Figures 1–2.

**A century on glass.** Schaefer (2016), [the Harvard light curve](https://arxiv.org/pdf/1601.03256), §§2–3. Hippke et al. (2016), [calibration of the digitised plates](https://arxiv.org/abs/1601.07314). Schaefer et al. (2018), [later observations and defence of the Harvard interpretation](https://arxiv.org/abs/1806.09911), abstract, introduction and note 1. Hippke et al. (2017), [the Sonneberg and Sternberg plates](https://arxiv.org/abs/1609.09290). Castelaz and Barker (2018), [the Maria Mitchell plates](https://arxiv.org/pdf/1803.01943), §3.1, Table 2 and Figure 7. Montet and Simon (2016), [the full-field Kepler images](https://doi.org/10.3847/2041-8205/830/2/L39).

**Pioneer.** JPL (2012), [recovering the tapes](https://www.jpl.nasa.gov/news/study-finds-heat-is-source-of-pioneer-anomaly/). Turyshev et al. (2012), [modelling thermal recoil and comparing it with tracking](https://arxiv.org/pdf/1204.2507), Tables I–III and Figure 4.

**Satellite streaks.** Mentuch Cooper et al. (2026), [satellite spectra and orbital identifications in HETDEX](https://iopscience.iop.org/article/10.3847/1538-3881/aeb0a7/meta), §§2.2–2.4 and 3.4, Table 1 and Figure 5.

**The search in Vela.** Tremblay and Tingay (2020), [radio observations towards the Vela supernova remnant](https://doi.org/10.1017/pasa.2020.27), §§2–4, Tables 1–3 and Figures 1–4.

---

[← 9 · Forensic SETI](09-The-Hunt-for-Alien-Technology.md) · [Contents](../README.md#chapters) · [11 · Technology history →](11-The-Missing-Technological-Discontinuity.md)
