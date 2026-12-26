from collections import Counter, defaultdict
from fractions import Fraction as Q

N = 16
trees = []
# The integer index of a child identifies its rooted isomorphism class.
def branches(left, first=0):
    if left == 0:
        yield ()
        return
    for i in range(first,len(trees)):
        size = trees[i][0]
        if size > left:
            break
        for tail in branches(left-size, i):
            yield (i,)+tail

# Only the two 5-vertex patterns need explicit structural encodings.
leaf = ()
edge = (leaf,)
plus = (((leaf,leaf),),)
minus = (leaf,(edge,))
small = {}
rows = defaultdict(lambda:[0,0,0,0,0])
pairs = {}
moments = defaultdict(lambda:[0,0,0])
for n in range(1,N+1):
    for kids in branches(n-1):
        a, d, w, h, score = 1, 0, 0, 0, 0
        for i in kids:
            _,ai,bi,wi,hi,si = trees[i]
            a, d = a*wi, d*wi+a*ai
            h += hi+w*bi
            w += bi
            score += si
        if n <= 5:
            shape = tuple(sorted(small[i] for i in kids))
            small[len(trees)] = shape
            score += (shape == plus)-(shape == minus)
            if score:
                pairs[score] = len(trees)
        b = a+d
        trees.append((n,a,b,w,h,score))
        assert 5*abs(score) <= n
        line = rows[n,score]
        for i,v in enumerate((1,a,b,w,h)):
            line[i] += v
        for k in range(2,7):
            t = moments[n,k]
            t[0] += score*w**k
            t[1] += score*a*w**(k-1)
            t[2] += score*b

counts = Counter(n for n,a,b,w,h,q in trees)
assert len(trees) == 376464 and counts[16] == 235381
assert trees[pairs[1]] == (5,0,2,2,1,1)
assert trees[pairs[-1]] == (5,0,1,2,1,-1)
assert all(min(t) >= 0 for t in moments.values())
assert all(rows[n,q][0] == rows[n,-q][0] for n,q in list(rows))
assert rows[16,3][0] >= 1 and rows[16,-3][0] >= 1
az = [sum(line[1] for (n,q),line in rows.items() if n == k)
      for k in range(N+1)]
for i in range(1,N):
    for j in range(1,N-i):
        assert 2*counts[i+j+1] >= counts[i]*counts[j]
        if i+j+3 <= N:
            assert 2*az[i+j+3] >= az[i]*az[j]

def zeros():
    return [Q(0)]*(N+1)
def mul(f,g):
    return [sum(f[i]*g[n-i] for i in range(n+1)) for n in range(N+1)]
def add(*args):
    return [sum(row) for row in zip(*args)]
def scale(f,c):
    return [c*x for x in f]
def zexp(f):
    # y = z exp(f), with f[0] = 0
    y = zeros()
    y[1] = Q(1)
    for n in range(2,N+1):
        y[n] = sum(i*f[i]*y[n-i] for i in range(1,n))/(n-1)
    return y

for v in map(Q,('1/4','1/3','1/2','1','2','3','4')):
    R,A,B,W,X,D,H,J,K,S,P = [zeros() for _ in range(11)]
    for (n,q),line in rows.items():
        for poly,value in zip((R,A,B,W,X),line):
            poly[n] += v**q*value
    for n,a,b,w,h,q in trees:
        if 2*n > N:
            break
        for k in range(2,N//n+1):
            m, p = n*k, v**(k*q)
            D[m] += p/k
            H[m] += p*w**k/k
            J[m] += p*a*w**(k-1)
            K[m] += p*b
            S[m] += p*h
            P[m] += p*(k-1)*b*b
    d, e = zeros(), zeros()
    d[5], e[5] = v+1/v-2, 2*v+1/v-3
    assert R == add(zexp(add(R,D)),d)
    assert A == zexp(add(W,H))
    assert B == add(A,mul(A,add(A,J)),e)
    base = add(R,scale(d,-1))
    assert W == add(mul(base,add(B,K)),scale(d,2))
    g = add(B,K)
    assert X == add(mul(base,add(X,S,scale(add(mul(g,g),P),Q(1,2)))),d)
print('PASS')
