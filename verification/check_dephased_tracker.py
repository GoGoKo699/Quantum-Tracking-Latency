"""Can a dephasing memory still track a switch?"""
from math import sqrt

r = .25
c = 1/sqrt(2)
u = sqrt(1-r*r)
for retention in (0., .5, 1.):
    a, b, d = 1., 0., 0.
    cost = 0.
    for n in range(160):
        s = a+d
        b *= retention
        a, b, d = (c*c*a, c*c*u*a-c*r*b,
                   c*c*u*u*a-2*c*u*r*b+r*r*d)
        cost += abs(n-1)*(s-a-d)
    expected = r*r + (1-c*r*retention)/(1+c*r*retention)
    assert abs(cost-expected) < 1.e-10
    if retention == .5:
        assert cost < .91
    print("Retention", retention, "errors per flip", cost)
print("OK")
