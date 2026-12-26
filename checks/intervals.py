from collections import defaultdict
from fractions import Fraction as Q
from math import comb

N = 22
m = N + 1

# trees[n][(a,b,w)] = (number of shapes, sum of h)
def enumerate_states():
    trees = [{}, {(1,1,0): (1,0)}]
    forests = [{(1,0,0): (1,0)}]
    for n in range(1, N):
        F = defaultdict(lambda: [0,0])
        for j in range(1, n+1):
            for k in range(1, n//j+1):
                rest = forests[n-k*j]
                for (a,b,w),(g,h) in trees[j].items():
                    x, y, v = w**k, k*a*w**(k-1), k*b
                    u = j*g
                    r = j*(k*h + g*comb(k,2)*b*b)
                    for (A,D,W),(G,H) in rest.items():
                        pair = F[A*x, D*x+A*y, W+v]
                        pair[0] += u*G
                        pair[1] += u*H + G*(r+W*v*u)
        T = {}
        for (A,D,W),(G,H) in F.items():
            assert G % n == H % n == 0
            T[A,D+A,W] = F[A,D,W] = (G//n,H//n)
        forests.append(F)
        trees.append(T)
    return trees

trees = enumerate_states()
counts = [sum(g for g,h in T.values()) for T in trees]
assert counts[1:11] == [1,1,2,4,9,20,48,115,286,719]
assert counts[N] == 97055181

def totals():
    rows = []
    for T in trees:
        R = A = B = W = X = Y = 0
        for (a,b,w),(g,h) in T.items():
            R += g
            A += g*a
            B += g*b
            W += g*w
            X += h
            Y += 2*h + g*(a*a+2*b*w)
        rows.append((R,A,B,W,X,Y))
    for n in range(1,N+1):
        R,A,B,W,X,Y = rows[n]
        t, u = 2*R, 2*(B+X)
        for i in range(1,n):
            r,a,b,w,h,_ = rows[i]
            s,d,e,v,k,_ = rows[n-i]
            t -= r*s
            u -= 2*r*k + a*d + 2*b*v
        if n % 2 == 0:
            t += rows[n//2][0]
            u += rows[n//2][5]
        assert t % 2 == u % 2 == 0
        print(n,t//2,u//2)
totals()

# Coefficients of the four finite sums, with n <= N and 2 <= k <= m.
D, H, J, K = [[Q(0)]*(N*m+1) for _ in range(4)]
for n in range(1,N+1):
    moment = defaultdict(int)
    mixed = defaultdict(int)
    B = 0
    for (a,b,w),(g,h) in trees[n].items():
        moment[w] += g
        mixed[w] += a*g
        B += b*g
    for k in range(2,m+1):
        i = n*k
        D[i] += Q(counts[n],k)
        H[i] += Q(sum(g*w**k for w,g in moment.items()),k)
        J[i] += sum(g*w**(k-1) for w,g in mixed.items())
        K[i] += B

def ev(poly,x):
    v = Q(0)
    for a in reversed(poly):
        v = v*x+a
    return v

# Outward bounds for log(y), y >= 1.
def log_bounds(y):
    assert y >= 1
    u = (y-1)/(y+1)
    p = 32
    lo = 2*sum(u**(2*i+1)/(2*i+1) for i in range(p))
    return lo, lo+2*u**(2*p+1)/((2*p+1)*(1-u*u))

def tail(x,c):
    return (x*(c*x)**N + x**m)/(1-x)

rho_lo, rho_hi = Q('0.3383218568'), Q('0.3383218570')
lambda_lo, lambda_hi = Q('0.308958410'), Q('0.308958415')
xi_L, xi_U = Q('0.604301358'), Q('0.604301382')
y0 = Q('0.693153')
assert 0 < lambda_lo < lambda_hi < rho_lo < rho_hi < 1
assert 0 < xi_L < xi_U < 1
assert log_bounds(1/rho_lo)[0] > 1+ev(D,rho_lo)+tail(rho_lo,1)/2
assert log_bounds(1/rho_hi)[1] < 1+ev(D,rho_hi)
assert log_bounds(xi_L/lambda_lo)[0] > xi_L+ev(D,lambda_lo)+tail(lambda_lo,1)/2
assert log_bounds(xi_U/lambda_hi)[1] < xi_U+ev(D,lambda_hi)

e = tail(lambda_lo,Q(3,2))
j, h, k = ev(J,lambda_lo)+e, ev(H,lambda_lo)+e, ev(K,lambda_lo)+3*tail(lambda_lo,1)
assert log_bounds(y0/lambda_lo)[0] > xi_L*(y0*(1+j+y0)+k)+h
j, h, k = ev(J,lambda_hi), ev(H,lambda_hi), ev(K,lambda_hi)
v = 1/y0-xi_U*(1+j+2*y0)
assert log_bounds(y0/lambda_hi)[1] + v*v/(4*xi_U) < xi_U*(y0*(1+j+y0)+k)+h
assert Q('1.09504011') < rho_lo/lambda_hi < rho_hi/lambda_lo < Q('1.09504013')

# Intervals for the prefactor C. A dot denotes x d/dx.
def dot(poly,x):
    return ev([i*q for i,q in enumerate(poly)],x)

def d1(x,c):
    return ((N+1)*x*(c*x)**N + x**m)/(1-x)

def d2(x,c):
    return (2*(N+1)*x*(c*x)**N + (m+1)*x**m)/(1-x)**2

R0, R1 = Q('0.60430135'), Q('0.60430139')
assert 0 < R0 < R1 < 1
assert log_bounds(R0/lambda_lo)[1] < R0+ev(D,lambda_lo)
assert log_bounds(R1/lambda_hi)[0] > R1+ev(D,lambda_hi)+tail(lambda_hi,1)/2
c = Q(3,2)
j0, j1 = ev(J,lambda_lo), ev(J,lambda_hi)+tail(lambda_hi,c)
a0, a1 = Q('0.6931530'), Q('0.6931532')
assert 0 < a0 < a1
assert R1*a0*(1+j1+2*a0) < 1 < R0*a1*(1+j0+2*a1)
p0, p1 = 1+dot(D,rho_lo), 1+dot(D,rho_hi)+d1(rho_hi,1)

def measure(x,r,b,j,up):
    k = ev(K,x) + up*3*tail(x,1)
    dr = r*(1+dot(D,x)+up*d1(x,1))/(1-r)
    dh = dot(H,x)+up*2*d1(x,c)
    dj = dot(J,x)+up*d2(x,c)
    dk = dot(K,x)+up*3*d2(x,1)
    return 1+dh+dr*(b*(1+j+b)+k)+r*(b*dj+dk)

m0 = measure(lambda_lo,R0,a0,j0,0)
m1 = measure(lambda_hi,R1,a1,j1,1)
C2lo = (1+j0+2*a0)**2 * m0**3 / ((1/a0**2+2*R1)*p1**3)
C2hi = (1+j1+2*a1)**2 * m1**3 / ((1/a1**2+2*R0)*p0**3)
assert Q('6.8077')**2 < C2lo < C2hi < Q('6.8078')**2
# The analytic lower bound on mu from the derivative comparison.
assert m1 > 0 and 2500*R0*lambda_lo**5 > m1
print('PASS')
