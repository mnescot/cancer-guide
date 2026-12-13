"""Independent checks for the textbook's worked numerical examples."""
from math import exp, log, sqrt, isclose, ceil
from pathlib import Path
import numpy as np
import runpy

root = Path(__file__).resolve().parents[1]
checked = set()


def verify(chapter, actual, expected, tol=0.00051):
    assert isclose(actual, expected, abs_tol=tol), (chapter, actual, expected)
    checked.add(chapter)


verify(1, (165/5, 125/3)[1], 41.67, .005)            # stage migration by hand
verify(1, 195/8, 24.375)
verify(2, 1/(1+exp(0.1)), .475)                      # worked example 2.1
verify(2, .2*.8 + (.5-.2)**2, .25)                   # Brier decomposition
verify(2, 1/(1+exp(-.5625)), .637)                   # one gradient step
verify(2, 10/12, .833)                               # AUC by counting pairs
verify(3, (7-4-5)/60*100, -3.33, .005)
verify(4, 1-.98**5, .0961)
verify(5, (20*.1+4*.6)/24, .183)
verify(6, 1-(300-85)/19900, .9892)
verify(7, sqrt(.64**2*(2/80+1/20)), .175)
verify(7, .25*(1-exp(-.16*12)), .213)
verify(8, sqrt(.12*.88/100*(1+99*.02)), .056)
verify(9, sqrt(.1045/.2045), .715)
verify(10, (8/11)**2*.04 + (3/11)**2*.09 + 2*8*3*.01/121, .0318)
verify(11, 2*800/1800, .889)
verify(12, ceil(log(.05)/log(.998)), 1497)
verify(12, 1-.996**200, .551)
verify(13, (126+.5*(162-144))/200, .675)
verify(14, log(2+exp(-2)), .759)
verify(15, (12+5)/20, .85)
verify(16, sum(p*(1-p) for p in [.7,.65,.4,.25])/100, .00865, 1e-9)
verify(17, (80-8+12)/100, .84)
verify(17, .98*.97*.90*.95, .813)
verify(18, 1000-(95*6+5*70), 80)
verify(19, 1-.99**24, .214)
verify(20, 200**2/(80*1.25**2+20*5**2), 64)
verify(21, (60*3+5*9)/65, 3.46, .005)
z, n, k = 1.96, 10, 7
bounds = np.roots([n+z**2,-2*k-z**2,k*k/n])
verify(22, min(bounds), .397)
verify(22, max(bounds), .892)
verify(23, .95**(1/20), .99744)
verify(24, (24+18+6+4)/.8, 65)
verify(25, 12000*4*3, 144000)
verify(26, sqrt(2)/.25, 5.66, .005)
verify(27, sqrt(200*.2*.8*1.4), 6.69, .005)

work = root/'companion'/'ch28'
scope = {}
for f in ('example.py', 'explore.py', 'recipe_policy.py', 'recipe_shift.py'):
    scope = runpy.run_path(str(work/f), init_globals=scope)
assert scope['tab']=={'both':(95,40),'candidate only':(85,51),
                      'baseline only':(85,22),'neither':(455,68)}
np.testing.assert_allclose(np.quantile(scope['diff'], [.05,.5,.95]), [22,26,31])
np.testing.assert_allclose(scope['compare'](3), [.5028,.3425,.5056,.4833,.2833,.6833])
verify(28, scope['brier'], .1632)
verify(28, scope['expected_yield'], .4997)
verify(29, 1 + 199*(.25/1.25), 40.8)                 # design effect
verify(29, 1200/40.8, 29.4, .05)
verify(29, 1 + 49*.4, 20.6)
# Independent percentage-point calculations from the Chapter 30 table.
verify(30, ((8 + 8 + 14 + 15) - (18 + 18 + 10 + 7)) / 4, -2)
verify(30, ((8 + 14 + 15) - (18 + 10 + 7)) / 3, .667)
verify(30, (8 + 14 + 12 - 35) / 3, -.333)
se = sqrt((22.12 + 21.04 + 19.26) / 9)
verify(30, se, 2.634)
verify(30, 2/3 - 1.96*se, -4.50, .005)
verify(30, 2/3 + 1.96*se, 5.83, .005)
assert checked == set(range(1,31))
print("Numerical spot checks passed in chapters 1 to 30.")
