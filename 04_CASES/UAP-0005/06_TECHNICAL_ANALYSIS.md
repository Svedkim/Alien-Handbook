# What can the drawing tell us?

Run `python3 recheck.py` in this directory. [Code](recheck.py) uses only the Python standard library. Exploratory checks against L1.1. Calculated digits below document reproducibility, not field precision.

## Six distances for four marks

[File drawing, PDF 38](https://media.uap-archive.org/pursue-docs/65_HS1-834228961_62-HQ-83894_Serial_438.pdf#page=38) (189). Read lengths rather than measuring the sketch. Number the marks clockwise from lower left on the page. Compare the [Stanford plate, PDF 53](https://cufos.org/PDFs/1965_04_24_Socorro/1964_04_24_US_NM_Socorro_CUFOS_Zamora_Files1%264R.pdf#page=53) and [Powers map, PDF 166](https://cufos.org/PDFs/books/The_Hynek_UFO_Report.pdf#page=166) (197, 211). Redrawings help read faint digits such as the leading 1 on the left side. They may inherit the same numbers.

| Segment | 12 | 23 | 34 | 41 | 13 | 24 |
|---|---:|---:|---:|---:|---:|---:|
| Reading, feet and inches | 13′2½″ | 9′7½″ | 11′10½″ | 14′9½″ | 14′5½″ | 19′6½″ |
| Inches | 158.5 | 115.5 | 142.5 | 177.5 | 173.5 | 234.5 |

Assume one point per mark, distances in a plane and a convex layout. Place 1 at the origin and 3 at (e, 0). For each remaining vertex set x = (left² + e² − right²)/(2e) from distances to 1 and 3. Take y = ±√(left² − x²), opposite signs. Compute the missing diagonal from its endpoints and the angular departure from perpendicular as arcsin(|Δx|/length).

| Baseline | Predicted other diagonal | Predicted minus written | Acute angle |
|---|---:|---:|---:|
| 13 | 234.410 in | −0.090 in | 89.590° |
| 24 | 173.360 in | −0.140 in | 89.590° |

That is close internal agreement. It cannot recover original survey accuracy. A different digit on 13 matters for closure. With 172.5 or 174.5 in the prediction becomes 235.048 or 233.765 in. Moving each of four sides and baseline 13 by −1, 0 or +1 inch gives 243 scenarios. Among 146 also fitting 24 within one inch, the largest angular departure is 1.251°. These are chosen stress tests, without statistical weights or claimed error bounds.

Exact orthogonality requires opposite sums of squared sides to agree. In order a,b,c,d the difference a²+c²−b²−d² is **582 in²**. Shorten a,c by 582/[2(a+b+c+d)] ≈ 0.490 in and lengthen b,d equally. The crossing is now square and the predicted length of 24 is 234.397 in. The literal readings are neither perfectly planar as a set nor exactly orthogonal. Field perpendicularity remains possible. Choice of centre in a roughly 16 by 6 inch patch, uneven ground, rounding and unknown measuring procedure matter more than the computed decimal places.

## Which circle?

Hynek’s report (206) describes a circle and a central burn. The identity of the points matters. Perpendicular diagonals imply that **side midpoints** form a rectangle. Each line joining successive midpoints is parallel to a diagonal and half as long. So these midpoints share a circle, as the midpoint annotation in Powers’s drawing suggests. That adds no independent constraint. The four original vertices need not share a circle. For example (2,0), (0,1), (−2,0), (0,−1) have perpendicular diagonals but two different radii about the only possible centre.

The midpoint rectangle’s centre is the average of the four vertices, which need not coincide with the diagonal intersection. A finite burn patch near the middle is interesting. Testing exact coincidence requires an independently defined burn centre, common coordinates and uncertainty for both. The redrawings cannot supply those. A layout selected after seeing the marks, including which depressions to count (204), has no specified chance distribution. Neither a landing gear design nor a jig follows from a near right angle.

## Other checks

- **Speed (184, 195, 200, 208).** Six miles in three minutes gives 120 mph if both are a travelled distance and a timed interval. The figure would be an average. F describes clearing the mountain while B retains a mountain backdrop. A landmark supplies a direction. The object might have disappeared well in front of it. The roughly 20 s in F includes running, taking cover and returning to radio. Substituting it into the same division compounds two incompatible reconstructions. No defensible velocity or acceleration.
- **Scale (180, 183).** If the first apparent width was 3° at 0.5–1 mile, 2 × range × tan(1.5°) gives 138–277 ft. This illustrates how much is being assumed by taking both guesses literally. The later four-foot estimate concerns a different phase and feature. Do not combine them into one nozzle measurement.
- **Force (188, 204).** Load depends on actual contact area and stress across it. Displaced soil does not specify bearing resistance, moisture, penetration angle, impulse, repeated pressing or simultaneous loading. No matched penetration curves or scaled before-and-after profiles. Four impressions cannot yield vehicle mass.
- **Wind and noise (180, 184, 201, 206).** Reported south to southwest wind puts a southwest course across or into it. Testing drift needs simultaneous wind at object height and a ground track. Testing acoustic disappearance needs a source level, terrain profile, listener position, wind and background. Neither comparison has those inputs.
