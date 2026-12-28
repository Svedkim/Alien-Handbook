"""Exploratory sky and bearing checks for L1, standard library only."""
from datetime import datetime, timedelta
from math import asin, atan2, cos, degrees, radians, sin, sqrt

gate = 52.089981, 1.427463
tower = 52.083940, 1.574246
# RA in hours/minutes/seconds, declination in signed degrees/minutes/seconds
stars = {"Sirius": (6,45,8.9,-16,42,58), "Vega": (18,36,56.3,38,47,1),
         "Deneb": (20,41,25.9,45,16,49), "Spica": (13,25,11.6,-11,9,41)}


def sky(star, time, place=gate):
    h,m,s,d,u,v = stars[star]
    delta = radians(d + (1 if d >= 0 else -1)*(u/60+v/3600))
    ra = 15*(h+m/60+s/3600)
    days = (time - datetime(2000,1,1,12)).total_seconds()/86400
    lat,lon = place
    hour = radians((280.46061837+360.98564736629*days+lon-ra) % 360)
    p = radians(lat)
    east = -cos(delta)*sin(hour)
    north = sin(delta)*cos(p)-cos(delta)*cos(hour)*sin(p)
    up = sin(delta)*sin(p)+cos(delta)*cos(hour)*cos(p)
    return degrees(atan2(east,north)) % 360, degrees(asin(up))


def baseline(start, end):
    a,b,c,d = map(radians, start+end)
    x = cos(c)*sin(d-b)
    y = cos(a)*sin(c)-sin(a)*cos(c)*cos(d-b)
    q = sin((c-a)/2)**2+cos(a)*cos(c)*sin((d-b)/2)**2
    return degrees(atan2(x,y)) % 360, 12742*asin(sqrt(q))


def separation(pair, target):
    x,y,a,b = map(radians, pair+target)
    return 2*degrees(asin(sqrt(sin((y-b)/2)**2+cos(y)*cos(b)*sin((x-a)/2)**2)))


if __name__ == "__main__":
    assert abs(separation((355,10),(5,10))-9.8477)<0.001
    assert baseline((0,0),(0,1))[0]==90
    bearing, distance = baseline(gate,tower)
    print("Minimum planar displacements, km", [distance*sin(radians(a-bearing)) for a in (105,115)])
    print("Sirius 0330", sky("Sirius",datetime(1980,12,28,3,30)))
    print('Gate to tower, true degrees and km', baseline(gate,tower))
    print('Maximum bearing change at 2 km radius', degrees(asin(2/baseline(gate,tower)[1])))
    for name,h,m,target in [('Spica',1,55,(110,0)),('Spica',2,44,(110,0)),
                            ('Vega',3,5,(0,10)),('Deneb',3,5,(0,10)),
                            ('Sirius',3,15,(180,10)),('Sirius',4,0,(180,10))]:
        t = datetime(1980,12,28,h,m)
        pos = sky(name,t)
        tests = [sky(name,t+timedelta(days=day,minutes=minute))
                 for day in (-2,-1,0,1) for minute in (-15,0,15)]
        errors = [separation(point,target) for point in tests]
        print(name,t.time(), 'az,alt', *[round(z,2) for z in pos],
              'offset, grid min/max',*[round(z,2) for z in (separation(pos,target),min(errors),max(errors))])
    print('N pair separation',separation(*(sky(n,datetime(1980,12,28,3,5)) for n in ('Vega','Deneb'))))
    print('Scale illustration only',[(n, 0.5*7/n) for n in (10,50,100)])
