from math import log2
def divergence(p,q):
    return sum(x*log2(x/y) for x,y in zip(p,q) if x)
# Independent recomputation of the extension identity for a correlated W,F distribution.
p=[.37,.03,.08,.52]
w=[sum(p[:2]),sum(p[2:])]
f=[p[0]+p[2],p[1]+p[3]]
q=[.7,.3]
prod=lambda a,b:[x*y for x in a for y in b]
extra=divergence(p,prod(q,f))-divergence(w,q)
assert abs(extra-divergence(p,prod(w,f)))<1e-12 and extra>0
for E in [1,10,10000]:
    for M in [0,1,3]:
        assert (2*E+2*M+1)/(E+1)<=3+2*M
print('Conditional extension information in bits',extra)
