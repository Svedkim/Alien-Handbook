"""L1 documentary arithmetic. Python 3, no external dependencies."""
from datetime import date
from math import isclose

event = date(1967, 5, 20)  # EV-0129
dates = [
    (1967, 7, 24), (1967, 7, 27), (1967, 7, 28),  # 158,162,154
    (1968, 1, 17), (1968, 5, 19), (1968, 5, 20), (1968, 6, 13)  # 148,175,168,171
]
days = [(date(*d) - event).days for d in dates]
assert days == [65, 68, 69, 242, 365, 366, 390]
print('elapsed calendar days', days)
for square_inches in (0.5 * 8, 100):  # EV-0163 rectangle and reported ceiling
    print(square_inches, 'in² ->', round(square_inches * 2.54**2, 4), 'cm²')
assert isclose(100 * 2.54**2, 645.16)


def separation(a, b):
    return abs((a - b + 180) % 360 - 180)


assert separation(20, 255) == 125  # EV-0154, same north assumed
print('bearing separation in degrees, direct / reciprocal', separation(20, 255), separation(200, 255))
print('conditional radial overhang ft', [(width - 15) / 2 for width in (35, 40)])  # 132,155
print('silver point difference, percentage points', 96 - 93)  # 171
