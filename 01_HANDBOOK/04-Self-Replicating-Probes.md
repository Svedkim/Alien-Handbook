# 4 · Self-Replicating Probes and the One Civilisation Argument

Research cutoff 4 October 2026 · [Contents](../README.md#chapters)

Imagine a machine that reaches another star, builds a factory and sends out successors. If its descendants can do the same, one civilisation might set in motion a process that outlives its founders. Would that be enough to spread machines across the Galaxy?

## What counts as one success?

A *von Neumann probe* is a proposed machine or group of machines capable of making functional successors. The claim that one success would suffice has very different implications depending on what succeeds.

| Achievement | What it establishes |
| --- | --- |
| One successful flight | A craft reaches its destination. |
| One successful local copy | A production system makes a working successor under particular conditions. |
| A persistent spreading lineage | Descendants repeatedly establish production and launch facilities at new sites. |

Only the third achievement gives us a mechanism for sustained expansion from a single start. Even then, the distances between suitable sites and the time available determine how far the descendants can spread.

One civilisation could launch many probes and redesign them after failures. If the descendants became independent, they could continue after the loss of the home system. Independence is a design choice. In Barlow’s (2013) proposal, for example, machines share the work of gathering materials and assembling successors, but their control system retains a role for messages from home. His estimate of rapid exploration assumes that the transport and manufacturing problems have been solved.

## Failed branches can still leave a growing lineage

How often could an expedition fail before the whole enterprise died out? Consider an idealised branching process (Abraham and Delmas, 2024). Each site sends out a fixed number of expeditions and then retires. A successful expedition establishes a new site with the same ability to launch successors. Assume independent attempts, constant odds, unlimited suitable destinations and no competition for resources.

Suppose each site launches twice and each expedition has a 60 per cent chance of success. A site then leaves an average of 1.2 successors. Yet a single founder’s lineage has a **4/9 chance of dying out** and a 5/9 chance of surviving indefinitely. Two launches can both fail, and even descendants of a successful launch can leave no successors. With two attempts per site, reducing the chance of success to 50 per cent or less makes eventual extinction certain.

Now give each site three attempts, each with a 40 per cent chance of success. The average is still 1.2 successors per site. The difference shows up in the very first generation. The chance that every expedition fails rises from 16 per cent to 21.6 per cent. Over the whole life of the lineage, the chance of extinction rises from **44.4 per cent to 55.7 per cent**.

<details>
<summary>How do we get the extinction probabilities?</summary>

Let $q$ be the chance that a lineage has died out by a given generation. Start with $q = 0$ because the founder is alive. In the three-attempt example, an expedition can fail outright (probability $0.6$) or establish a new site whose line dies out within that many generations (probability $0.4q$). For the founder’s line to be extinct by the next generation, all three attempts must end in one of those ways.

Replace $q$ with $(0.6 + 0.4q)^3$ for each additional generation. The result approaches 0.5572. For two attempts at 60 per cent, use $(0.4 + 0.6q)^2$ instead. The result approaches 4/9.

</details>

These figures illustrate a property of the model. We have no measured success rate for such expeditions. In a real fleet, several founders could offer protection against bad luck, but a software defect or dependence on a scarce material might disable many branches at once. Varied designs and independent production could reduce that risk.

Could faulty descendants destroy the rest? In Forgan’s (2019) model, predatory probes coexist with substantial populations of their prey. The model starts with both types already present, treats their numbers as continuous, holds the stars fixed and assumes resources do not run out. It tests what predation could do under those conditions. How often a destructive variant might arise remains open.

A population can also grow without travelling far. Machines may revisit existing sites or exhaust the resources of one region. In the [settlement model discussed in Chapter 3](03-Kardashev.md#persistent-expansion-and-rare-lineages), moving stars bring fresh destinations within range even as individual settlements disappear (Carroll-Nellenback et al., 2019). The model assumes that each new settlement can launch successors. For a fleet of machines, that assumption is the central engineering problem.

## The factory must reproduce its essential functions

A factory could produce almost all its mass locally and still depend on one tiny imported component. Once the last spare fails, can the factory make a replacement or build a substitute?

NASA’s study of a proposed self-replicating lunar factory asked whether the system could supply the materials, energy and information it needed to make all its essential parts in sufficient quantities and on time. The study outlined how to assess this *closure* and left a full demonstration open (Freitas and Gilbreath, 1982). Even a factory that makes every part still needs raw materials, an energy source and somewhere to discharge heat.

The factory might consist of many machines that maintain one another. A small initial payload could build tools, use those tools to make more equipment and eventually assemble an industrial network. For that sequence to work, the early machines have to last until their replacements can be made. Imported spares could support a finite number of generations if the mission carried enough of them.

Metzger et al. (2013) proposed building Solar System industry in stages, starting with imported equipment and remote operation from Earth. Later stages would transfer more production and control to the site. At another star, even a request for help would take years to reach home. The founding machines would have to handle urgent problems locally.

A working electric motor illustrates the gap between making a component and renewing a factory. Ellery et al. (2025) used prepared materials to print motor parts and assembled them by hand. The motor ran, although the windings limited its performance. A self-replicating system would also have to obtain and process the materials, inspect and assemble the parts and maintain or replace the printers and control electronics.

Machines could work on bodies quite unsuitable for people. Low gravity might ease launches, while dispersed ores could make extraction costly. A fleet that can use only a few kinds of deposit has fewer destinations to choose from. The factory design helps determine how far the fleet can go.

## Physical constraints need a specified mission

A ten-light-year journey lasting 2,000 years requires an average speed of 0.005*c*, where *c* is the speed of light. How long until the next launch? A generation includes whatever time the machines need to slow down, survey the destination, gain access to resources, build equipment and prepare the next flight. Some tasks could overlap. A viable lineage might still advance very slowly.

Faster travel shortens the cruise but increases the damage that gas and dust can inflict. Hoang et al. (2017) calculated that damage for particular materials, spacecraft shapes and interstellar conditions, chiefly at speeds of 0.05–0.5*c*. The much slower example above would need a separate calculation.

A dormant spacecraft must retain enough working equipment to restart. A system that repairs itself in flight needs power, parts and control. NASA’s guidance on spacecraft electronics distinguishes cumulative radiation damage from transient events and independent failures from those with a common cause (NASA Engineering and Safety Center, 2024). A spare exposed to the same damaging conditions as the original might fail when needed most.

## Apollo and industrial dependence

Apollo took astronauts to the Moon while the industrial system that built their spacecraft stayed on Earth. NASA (2019) estimates that the programme employed about 400,000 Americans at its peak. That figure describes a human programme. The useful lesson for a probe is to identify which of the functions performed at home it would have to reproduce at its destination.

Even propulsion can shift the industrial burden from one place to another. For a rocket carrying its own propellant, the mass ratio depends on exhaust velocity and the changes in speed the mission requires (NASA Glenn Research Center, n.d.). In the [Starshot design](03-Kardashev.md#capabilities-depend-on-the-mission), the sail leaves the laser that accelerated it behind (Parkin, 2018). To launch a similar sail onwards, the new site would need access to a suitable beam. A flyby alone would deliver neither the beam source nor a factory ready to build it.

## What the missing drones tell us

No observation reviewed here establishes that an extraterrestrial probe has reached the Solar System. How likely would our searches have been to recognise one?

A working industrial site, a passing spacecraft and a small dormant probe offer very different opportunities for discovery. The [Solar System searches in Chapter 1](01-Great-Silence.md#the-solar-system-is-a-different-search-domain) illustrate the limits of tests for active transmitters. Identifying inactive hardware poses a different problem.

In a conference preprint, Lazio (2026) found only rough constraints on technological objects in the Solar System. In another, Kelahan et al. (2026) tested an automated search for unusual features in selected lunar images, including images of known landed hardware. A map of anomalies across the Moon remained future work. To judge a prediction of widespread probes, we would need estimates of how many should survive, where they should be and how likely searches of those places would be to recognise them.

## Testing the physical filter hypothesis

Physical constraints could help explain the silence if they make successful, detectable lineages rare enough across all the opportunities to establish them. A shared manufacturing failure might end every branch. Suitable destinations might be too far apart, or each new factory might take too long to build. The frequency and reach of these obstacles remain unknown.

A machine that repeatedly built working successors from local raw materials would weaken the case for an insurmountable manufacturing barrier. A failure common to otherwise independent designs would strengthen it. Finding a machine of demonstrably extraterrestrial manufacture would settle the question of technology beyond Earth while leaving its ability to reproduce and the extent of its lineage open.

The time between generations depends on both travel and construction. What would change if a message, a machine or an entire factory could reach another star ahead of light? [Chapter 5](05-Faster-Than-Light.md) examines those possibilities separately.

## References

Abraham, R., and Delmas, J.-F. (2024). [First posted in 2015](https://arxiv.org/abs/1506.05571v3). *An introduction to Bienaymé–Galton–Watson trees and their local limits*. Lecture notes, arXiv:1506.05571v3.

Barlow, M. T. (2013). [Galactic exploration by directed self-replicating probes, and its implications for the Fermi paradox](https://doi.org/10.1017/S1473550412000419). *International Journal of Astrobiology*, 12(1), 63–68. Author manuscript arXiv:1206.0953v2.

Carroll-Nellenback, J., Frank, A., Wright, J. T., and Scharf, C. (2019). [The Fermi Paradox and the Aurora Effect: Exo-civilization settlement, expansion, and steady states](https://doi.org/10.3847/1538-3881/ab31a3). *The Astronomical Journal*, 158, 117. Author manuscript arXiv:1902.04450v2.

Ellery, A., Elaskri, A., Paranthaman, M. P., and Bernier, F. (2025). [Experiments in 3D Printing Electric Motors](https://doi.org/10.3390/machines13080679). *Machines*, 13(8), 679.

Forgan, D. H. (2019). [Predator-prey behaviour in self-replicating interstellar probes](https://doi.org/10.1017/S1473550419000053). *International Journal of Astrobiology*, 18(6), 552–561. Author manuscript arXiv:1903.00770v1.

Freitas, R. A., Jr., and Gilbreath, W. P., eds. (1982). [Advanced Automation for Space Missions: Proceedings of the 1980 NASA/ASEE Summer Study](https://ntrs.nasa.gov/citations/19830007077). NASA Conference Publication 2255.

Hoang, T., Lazarian, A., Burkhart, B., and Loeb, A. (2017). [The Interaction of Relativistic Spacecrafts with the Interstellar Medium](https://doi.org/10.3847/1538-4357/aa5da6). *The Astrophysical Journal*, 837, 5. Author manuscript arXiv:1608.05284v2.

Kelahan, C., Angerhausen, D., Lesnikowski, A., and Bickel, V. T. (2026). [A Machine Learning Based Search for Lunar Anomalies](https://arxiv.org/abs/2608.09350v1). Conference preprint submitted to the Proceedings of IAU Symposium 404; arXiv:2608.09350v1.

Lazio, T. J. W. (2026). [Solar System Technosignatures](https://arxiv.org/abs/2606.13797v1). Conference preprint based on an invited presentation at IAU Symposium 404; arXiv:2606.13797v1.

Metzger, P. T., Muscatello, A., Mueller, R. P., and Mantovani, J. G. (2013). [Affordable, Rapid Bootstrapping of the Space Industry and Solar System Civilization](https://arxiv.org/abs/1612.03238v1). *Journal of Aerospace Engineering*, 26(1), 18–29. Author manuscript arXiv:1612.03238v1, deposited 2016.

NASA (2019). [Faces of Apollo: Richard Kurkowski](https://www.nasa.gov/image-article/faces-of-apollo-richard-kurkowski/). Official history article, 15 July.

NASA Engineering and Safety Center (2024). [Failure-Tolerant Avionics for Crewed Space Systems: Recommended Best Practices](https://www.nasa.gov/wp-content/uploads/2023/05/nesc-ib-24-01986-failure-tolerant-avionics-for-crewed-space-systems-recommended-best-practices-7-11-24-nrb-ib-final.pdf). NESC-IB-24-01986, version 1.0, approved 11 July.

NASA Glenn Research Center (n.d.). [Ideal Rocket Equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/ideal-rocket-equation/). Official technical exposition, accessed 4 October 2026.

Parkin, K. L. G. (2018). [The Breakthrough Starshot System Model](https://doi.org/10.1016/j.actaastro.2018.08.035). *Acta Astronautica*, 152, 370–384. Author manuscript arXiv:1805.01306v3.

---

[← 3 · Kardashev](03-Kardashev.md) · [Contents](../README.md#chapters) · [5 · Faster-than-light travel →](05-Faster-Than-Light.md)
