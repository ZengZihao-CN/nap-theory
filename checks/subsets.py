def canonical(T):
    def enc(v, p):
        return '(' + ''.join(sorted(enc(w, v) for w in T[v] if w != p)) + ')'
    return min(enc(v, -1) for v in range(len(T)))

def extend(shapes):
    out = {}
    for T in shapes:
        n = len(T)
        for v in range(n):
            U = [row[:] for row in T] + [[v]]
            U[v].append(n)
            out[canonical(U)] = U
    return list(out.values())

def direct(T):
    adj = [sum(1 << w for w in row) for row in T]
    full = (1 << len(T)) - 1
    minimal = []
    for F in range(1, full + 1):
        outside = full ^ F
        while outside:
            low = outside & -outside
            if (adj[low.bit_length()-1] & F).bit_count() == 1:
                break
            outside ^= low
        else:
            if all((G & F) != G for G in minimal):
                minimal.append(F)
    return len(minimal)

def rec(T, v, p):
    A, D, W, H = 1, 0, 0, 0
    for u in T[v]:
        if u == p: continue
        a, b, w, h = rec(T, u, v)
        H += h + b*W
        W += b
        A, D = A*w, D*w+A*a
    return A, A+D, W, H

def edge_score(T):
    # In a five-vertex side these two distance lists determine the shapes.
    result = 0
    for parent in range(len(T)):
        for root in T[parent]:
            todo, dist = [(root,parent,0)], []
            while todo and len(dist) <= 5:
                v,p,d = todo.pop()
                dist.append(d)
                todo.extend((u,v,d+1) for u in T[v] if u != p)
            levels = sorted(dist)
            result += (levels == [0,1,2,3,3])-(levels == [0,1,1,2,3])
    return result

def rooted_score(T,v,p):
    kids = [rooted_score(T,u,v) for u in T[v] if u != p]
    code = tuple(sorted(c for c,q in kids))
    score = sum(q for c,q in kids)
    return code, score+(code == ((((),()),),))-(code == ((),(((),),)))

# The two 11-vertex examples from Theorem 1.
for edges,score,count in [
    ([(6,7),(7,8),(8,9),(8,10)], 1,21),
    ([(6,7),(6,8),(8,9),(9,10)],-1,16)
]:
    example = [[] for _ in range(11)]
    for i,j in [(0,k) for k in range(1,7)]+edges:
        example[i].append(j)
        example[j].append(i)
    assert edge_score(example) == score and direct(example) == count

expected = [(1,1),(1,1),(1,1),(2,5),(3,11),(6,28),(11,68),
            (23,169),(47,414),(106,1092),(235,2814),(551,7589),(1301,20561)]
S = [[[]]]
for n in range(1, 14):
    if n > 1:
        S = extend(S)
    total = 0
    for T in S:
        f = direct(T)
        if n > 10:
            delta = edge_score(T)
        for v in range(n):
            a, b, w, h = rec(T, v, -1)
            assert f == b + h
            if n > 10:
                assert abs(delta-rooted_score(T,v,-1)[1]) <= 1
        total += f
    assert (len(S), total) == expected[n-1]
    print(n, len(S), total, flush=True)
print('PASS')
