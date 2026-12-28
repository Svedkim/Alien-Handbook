"""Socorro L1, EV-0189. Inches. Run with Python 3. No external inputs."""
from itertools import product
from math import asin, degrees, hypot, radians, sqrt, tan

sides = (158.5, 115.5, 142.5, 177.5)
e, f = 173.5, 234.5


def reconstruct(lengths, base):
    """Join two planar triangles on one diagonal with opposite vertices."""
    a, b, c, d = lengths

    def vertex(left, right):
        x = (left**2 + base**2 - right**2) / (2 * base)
        return x, sqrt(left**2 - x**2)

    u, v = vertex(a, b)
    w, h = vertex(d, c)
    span = hypot(u - w, v + h)
    return span, degrees(asin(abs(u - w) / span))


if __name__ == "__main__":
    assert abs(reconstruct((3, 4, 3, 4), 5)[0] - 5) < 1e-10
    assert reconstruct((5, 5, 5, 5), 6) == (8, 0)
    for s, base, other in [(sides, e, f), (sides[1:] + sides[:1], f, e)]:
        predicted, miss = reconstruct(s, base)
        print(f"base {base}  predicted {predicted:.4f}  residual {predicted-other:+.4f}  "
              f"departure from 90 degrees {miss:.4f}")
    for base in (e - 1, e, e + 1):
        print("baseline check", base, reconstruct(sides, base))
    a, b, c, d = sides
    delta = a*a + c*c - b*b - d*d
    # Add t to a,c and subtract t from b,d so the quadratic terms cancel.
    t = -delta / (2 * sum(sides))
    new = (a+t, b-t, c+t, d-t)
    print("square difference, coherent shift, revised fit", delta, t, reconstruct(new, e))
    assert reconstruct(new, e)[1] < 1e-10
    grid = [reconstruct(tuple(x+y for x,y in zip(sides, shifts)), e+shifts[4])
            for shifts in product((-1, 0, 1), repeat=5)]
    kept = [m for pred, m in grid if abs(pred-f) <= 1]
    print("grid, within 1 inch, maximum angular miss", len(grid), len(kept), max(kept))
    print("initial angular illustration, feet", [2*r*5280*tan(radians(1.5)) for r in (0.5, 1)])
    print("conditional mph", 6*60/3)
