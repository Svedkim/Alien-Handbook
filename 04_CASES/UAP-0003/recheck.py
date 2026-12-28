"""UAP-0003. Run with Python 3.10+. Published inputs, no fitted probabilities."""
from math import isclose

# C/Q activation: Mn, Zn, Cr, Cu, Ba, Sr. Bounds are extreme estimates.
ppm = [35,500,32,3.3,160,500]
error = [5,100,10,1,20,100]
detected_dow = [4.8,5,5.9,.4,2.6]  # last entry Hg
print("Detected ppm, different panels:",sum(ppm),round(sum(detected_dow),1))
print("Low, central, high detected totals and upper bounds on Mg %")
for sign in (-1,0,1):
    total = sum(ppm)+sign*sum(error)
    print(f"{total:.1f} ppm -> {100-total/10000:.5f}%")
assert isclose(sum(ppm),1230.3)
print("Sr wt %",ppm[-1]/10000,"patent minimum Mn / observed",1000/ppm[0])
print("Zn/Sr envelope",400/600,600/400)
for label,sr,ba,zn,ca in [('SU-Ia',916,301,27.8,4600),('SU-H',568,248,17.5,3230)]:
    print(label, "Zn/Sr",round(zn/sr,6),"factor below Colorado",round(sr/zn,2),
          "Ba/Sr",round(ba/sr,4),"four-element sum ppm",sr+ba+zn+ca)
# Density: illustrative two-phase model with additive volumes.
ref,observed = 1.741,1.866
print("Relative excess %",100*(observed/ref-1))
print("Minimum dense inclusion mass % in limiting model",100*(1-ref/observed))
# Amount percentages, not mass fractions. M = CIAAW reference range.
nom = [78.99,10.,11.01]
ranges = [(78.88,79.05),(9.988,10.034),(10.96,11.09)]
ci = [(79.16,79.40),(9.64,10.24),(10.70,11.00)]
for label,x in [('nominal',nom),('SU-H',[79.25,9.81,10.99]),
                ('Austin',[79.31,10.10,10.58]),('Cleveland',[79.28,9.94,10.85])]:
    ratios=[v/x[0] for v in x[1:]]
    shifts=[1000*(r/(n/nom[0])-1) for r,n in zip(ratios,nom[1:])]
    print(label, f"sum {sum(x):.2f}, exceeds rounding alone {abs(sum(x)-100)>.0150001}",
          "ratios",[round(r,6) for r in ratios],"per mille vs nominal",[round(t,2) for t in shifts])
for i,((lo,hi),(a,b)) in enumerate(zip(ranges,ci),24):
    print(i, "CIAAW vs Cleveland 95% intersection", (max(lo,a),min(hi,b)) if max(lo,a)<=min(hi,b) else None)
for label,sr,zn in [('Austin',[.74,9.10,7.03,83.12],[49.41,27.73,4.09,18.77]),
                    ('Cleveland',[.53,9.85,6.83,82.77],[46.99,28,4.37,19.70])]:
    print(label,"Sr sum",round(sum(sr),2),"87/86",round(sr[2]/sr[1],5),"4 Zn sum",round(sum(zn),2))

# Illustrative stress tests from the hostile review, not proposed corrections.
for factor in (23.1/14.3,14.3/23.1):
    print("scale",round(factor,5),"minimum detected ppm",round((sum(ppm)-sum(error))*factor,2),
          "maximum Mn ppm",round((ppm[0]+error[0])*factor,2))
print("Mg-24 if Cleveland triplet rescaled",100*79.28/(79.28+9.94+10.85))
