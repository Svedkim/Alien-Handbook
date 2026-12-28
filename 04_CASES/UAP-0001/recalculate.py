"""Delphos L1. Descriptive contrasts and conditional models only. Python 3.10+."""
from math import atan, degrees, pi
from statistics import mean
from itertools import product
from datetime import date

# B13 in C-3, A-2, D-3 order, then C-8, Center, A-9
a, b = (12.8, 15.8, 18.3), (6.1, 6.7, 6.4)
delta = mean(a)-mean(b)
print('Extract mg/g, means, ratio, delta and wt% delta',
      *(round(x, 5) for x in (mean(a), mean(b), mean(a)/mean(b), delta, delta/10)))
diff = [mean(a[:i]+a[i+1:])-mean(b[:j]+b[j+1:]) for i,j in product(range(3),repeat=2)]
print('Remove one per group, delta mg/g', min(diff), max(diff))
print('Smallest cross-group difference mg/g', round(min(a)-max(b),3))
for name, r, c in [('XPS carbon atomic %',(27.8,29.7,36.3),(16.5,15.1,16.0)),
                   ('bulk C wt% B7',(2.59,2.46,4.01),(2.52,2.93,2.04))]:
    print(name, 'means',round(mean(r),4),round(mean(c),4),'separation',round(min(r)-max(c),3))
# F9–11,19–20 and F47. Hypothetical 1 Ca per formula mass 618.
print('Conditional calcium ppm', [round(x*40.08/618*1000,1) for x in [34.8,12.8,10.6,10.1]])
print('Ca excess ppm, potassium fold, manganese fold',2400-912,round(1680/940,4),round(56/5.20,4))
print('Nominal N wt% in proposed silver salt',round(100*28.014/618,3))
# F16 fig 13. No gap correction or offset model. Illustration only.
area = pi/4 * (99*90-(99-15-30)*(90-12-22))*0.0254**2
print('Estimated angle at 75 and 90 ft if diameter 9 ft', [round(degrees(2*atan(4.5/r)),2) for r in (75,90)])
print('Outer aspect and idealized area m²',99/90, round(area,4))
print('Assumed uniform half-inch layer, kg excess at 1000/1300/1600 kg per m³',
      [round(area*0.0127*rho*delta/1000,3) for rho in [1000,1300,1600]])
print('Days to January visit', (date(1972,1,11)-date(1971,11,2)).days)
assert round(delta/10,3)==0.923 and min(a)>max(b)
assert 1.78 < 1680/940 < 1.80 and 2.97 < area < 3
