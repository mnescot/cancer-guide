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


verify(1, (7-4-5)/60*100, -3.33, .005)
verify(2, 1-.98**5, .0961)
verify(3, (20*.1+4*.6)/24, .183)
verify(4, 1-(300-85)/19900, .9892)
verify(5, sqrt(.64**2*(2/80+1/20)), .175)
verify(5, .25*(1-exp(-.16*12)), .213)
verify(6, sqrt(.12*.88/100*(1+99*.02)), .056)
verify(7, sqrt(.1045/.2045), .715)
verify(8, (8/11)**2*.04 + (3/11)**2*.09 + 2*8*3*.01/121, .0318)
verify(9, 2*800/1800, .889)
verify(10, ceil(log(.05)/log(.998)), 1497)
verify(10, 1-.996**200, .551)
verify(11, (126+.5*(162-144))/200, .675)
verify(12, log(2+exp(-2)), .759)
verify(13, (12+5)/20, .85)
verify(14, sum(p*(1-p) for p in [.7,.65,.4,.25])/100, .00865, 1e-9)
verify(15, (80-8+12)/100, .84)
verify(15, .98*.97*.90*.95, .813)
verify(16, 1000-(95*6+5*70), 80)
verify(17, 1-.99**24, .214)
verify(18, 200**2/(80*1.25**2+20*5**2), 64)
verify(19, (60*3+5*9)/65, 3.46, .005)
z, n, k = 1.96, 10, 7
bounds = np.roots([n+z**2,-2*k-z**2,k*k/n])
verify(20, min(bounds), .397)
verify(20, max(bounds), .892)
verify(21, .95**(1/20), .99744)
verify(22, (24+18+6+4)/.8, 65)
verify(23, 12000*4*3, 144000)
verify(24, sqrt(2)/.25, 5.66, .005)
verify(25, sqrt(200*.2*.8*1.4), 6.69, .005)

work = root/'companion'/'ch26'
scope = {}
for f in ('example.py', 'explore.py', 'recipe_policy.py', 'recipe_shift.py'):
    scope = runpy.run_path(str(work/f), init_globals=scope)
assert scope['tab']=={'both':(95,40),'candidate only':(85,51),
                      'baseline only':(85,22),'neither':(455,68)}
np.testing.assert_allclose(np.quantile(scope['diff'], [.05,.5,.95]), [22,26,31])
np.testing.assert_allclose(scope['compare'](3), [.5028,.3425,.5056,.4833,.2833,.6833])
verify(26, scope['brier'], .1632)
verify(26, scope['expected_yield'], .4997)
assert checked == set(range(1,27))
print("Numerical spot checks passed in all 26 chapters.")
