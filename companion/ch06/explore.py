# Same test, three prevalences: this test's net benefit, then "refer all".
for p in (.001, .01, .05):
    tp, fp = screen(n, p)
    print(p, round(net(tp, fp, n, .1), 5), round(net(n*p, n*(1-p), n, .1), 5))
assert net(*screen(n, .001), n, .1) < 0
