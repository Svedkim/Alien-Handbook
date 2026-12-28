"""UAP-0002 · Recheck L1 printed group means. Python 3.10+, standard library."""
from math import pi
from statistics import correlation as r
from itertools import combinations

# Police band idealisation, metres (EV-0053–54)
d = (2.20 + 2.40) / 2
print(f"width {(2.40-2.20)/2:.3f} m, annulus {pi*(2.40**2-2.20**2)/4:.4f} m²")
print(f"arc share {1.6/(pi*d):.4%}, station bound {30+17.5:.1f} m")
# J Tables 1, 3, 4, 6, 7. Distances in metres, means in nmol/mg (EV-0074–75).
x = [0, 1.5, 2.1, 3.5, 10]
a = [.36, 1.10, 1.16, 1.20, 1.30]
b = [.16, .26, .25, .19, .16]
bc = [.09, .11, .12, .16, .22]
g = [23.0, 11.6, 9.7, 8.8, 8.9]
late_a = [.89, .69, .69, .64, .65]
late_g = [2.3, 2.3, 3.2, 2.3, 2.6]

def summary(label, u, v):
    loo = [r(u[:i]+u[i+1:], v[:i]+v[i+1:]) for i in range(len(u))]
    print(f"{label}: n={len(u)} r={r(u,v):+.5f}, leave-one-out {min(loo):+.5f} to {max(loo):+.5f}")

for name, vals in [('Chl A',a), ('Chl B',b), ('beta carotene',bc), ('glucose',g)]:
    rises = sum(i < j for i,j in combinations(vals,2))
    print(f"{name}: centre vs G {100*(vals[0]/vals[-1]-1):+.2f}%, increasing pairs {rises}/10")
summary("C–F chlorophyll A, glucose", a[:4],g[:4])
summary("H–L chlorophyll A, glucose",late_a,late_g)
summary("G plus H–L chlorophyll A, glucose",a[-1:]+late_a,g[-1:]+late_g)
delta = [g[0]-value for value in g[1:]]
for exponent in (-1,-2,-3):
    summary(f"glucose contrast vs distance^{exponent}",[m**exponent for m in x[1:]],delta)

# L2. An eight-pair sensitivity check, not a recovered pairing key.
from statistics import linear_regression, mean, stdev
from math import sqrt, atan, sin
u = [.87,.81]+a[-1:]+late_a
v = [1.5,2.0]+g[-1:]+late_g
summary("B by age with G and H–L", u,v)
print(f"eight-point slope {linear_regression(u,v).slope:.5f}")
ratios = [a[0]/a[-1], b[0]/b[-1], .44/.52, bc[0]/bc[-1], .09/.23]
# Diagnostic only. Two-sided t tail via integrals of cos^(df-1), df 4 or 3.
for vals in [ratios,ratios[:1]+ratios[2:]]:
    df = len(vals)-1
    t = abs(mean(vals)-1)*sqrt(len(vals))/stdev(vals)
    theta = atan(t/sqrt(df))
    if df == 4:
        s = sin(theta)
        p = 1 - (s-s**3/3)*1.5
    else:
        p = 1 - (2*theta+sin(2*theta))/pi
    print(f"pigments n={len(vals)} mean ratio {mean(vals):.5f} nominal p {p:.5f}")
