from io import StringIO
out = StringIO()
fig.savefig(out, format="svg")
assert "<svg" in out.getvalue()
m, rate = 100, .7
width = 2*z*np.sqrt(rate*(1-rate)/m + z**2/(4*m*m))/(1+z**2/m)
print(round(width, 2))
assert width < 2*half[-1]
