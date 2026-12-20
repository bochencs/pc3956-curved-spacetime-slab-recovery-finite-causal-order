"""Finite order checks for a curved slab. Python >= 3.10 with NumPy, one thread."""
from math import sqrt, pi, log, exp, sin
import numpy as np

if not __debug__:
    raise SystemExit('Enable Python assertions.')


def bits(mask):
    while mask:
        x = mask & -mask
        yield x.bit_length() - 1
        mask ^= x


def lists(future):
    n = len(future)
    past = [0] * n
    for i,mask in enumerate(future):
        if mask >> n or mask < 0 or (mask >> i) & 1:
            raise ValueError('invalid strict order')
        for j in bits(mask):
            if future[j] & ~mask:
                raise ValueError('order is not transitively closed')
            past[j] |= 1 << i
    return past


def estimate(future,rho,h2,lower,curvature,threshold,diam):
    """Rows keyed by arbitrary labels 0,...,n-1, strict opens packed as Python integers."""
    n = len(future)
    past = lists(future)
    order = sorted(range(n),key=lambda j:past[j].bit_count())
    out = {}
    reach = [0]*n
    positive = directed = improved = 0
    for i in reversed(order):
        left = past[i].bit_count()
        right = future[i].bit_count()
        opt = {}
        direct = 0
        for j in bits(future[i]):
            directed += 1
            count = (future[i]&past[j]).bit_count()
            # Two differences overlap precisely on the open interval.
            masksize = past[j].bit_count()-left+right-future[j].bit_count()-count-2
            upper = min(diam,(sqrt(masksize/rho)+h2)**2/lower)
            if upper > threshold:
                continue
            direct |= 1 << j
            reach[i] |= (1 << j) | reach[j]
            weight = sqrt(max(0,sqrt(count/rho)-h2))/(pi/24*(1+curvature*upper**2))**.25
            if weight:
                positive += 1
                opt[j] = max(opt.get(j,0),weight)
        # Descendants with already computed nonzero paths can improve an edge row.
        edges = opt.copy()
        for j in bits(direct):
            w = edges.get(j,0)
            for k,value in out[j].items():
                opt[k] = max(opt.get(k,0),w+value)
            # A nonzero prefix can be followed by any zero-valued attainable suffix.
            if w:
                reached = reach[j]
                for k in bits(reached):
                    opt[k] = max(opt.get(k,0),w)
        improved += sum(v>edges.get(k,0)+1e-14 for k,v in opt.items())
        out[i] = opt
    return past,out,(directed,positive,improved)


def test_order():
    rng = np.random.default_rng(20261220)
    count = 0
    diff = 0
    for n in [8,27,55]:
        for i in range(9):
            a = np.triu(rng.random((n,n)) < .19,1)
            for k in range(n):
                a |= a[:,k,None]&a[None,k,:]
            perm = rng.permutation(n)
            a = a[perm][:,perm]
            f = [sum(1 << int(j) for j in np.where(row)[0]) for row in a]
            threshold = [1,.15,.4][i%3]
            p,tab,_ = estimate(f,80,.04,.8,1.65,threshold,1)
            w = np.full((n,n),-np.inf)
            np.fill_diagonal(w,0.)
            for x,y in zip(*np.where(a)):
                k = int(np.count_nonzero(a[x]&a[:,y]))
                z = ((a[:,y]&~a[:,x])|(a[x]&~a[y])).copy()
                z[x] = z[y] = False
                m = int(z.sum())
                upper = min(1.,(sqrt(m/80)+.04)**2/.8)
                if upper <= threshold:
                    w[x,y] = sqrt(max(0,sqrt(k/80)-.04))/(pi/24*(1+1.65*upper**2))**.25
                count += 1
            for k in range(n):
                w = np.maximum(w,w[:,k,None]+w[None,k,:])
            arr = np.array([[tab[x].get(y,0) for y in range(n)] for x in range(n)])
            diff = max(diff,float(np.max(abs(arr-np.maximum(w,0)))))
    assert diff<1e-11
    print('Order checks 27, pair counts',count,'maximum path discrepancy',float(format(diff,'.2g')))


def slab(seed=5931,rho=450.):
    R = .75
    length = 2.1
    volume = 4*pi*R**2*length
    rng = np.random.default_rng(seed)
    n = int(rng.poisson(rho*volume))
    t = np.sort(rng.random(n))
    z = rng.random(n)*length
    y = rng.standard_normal((n,3))
    y /= np.linalg.norm(y,axis=1)[:,None]
    future = [0]*n
    for i in range(n):
        ids = slice(i+1,n)
        r = abs(z[ids]-z[i])
        r = np.minimum(r,length-r)
        dt = t[ids]-t[i]
        spatial2 = (R*np.arccos(np.clip(y[ids]@y[i],-1,1)))**2+r*r
        fut = np.packbits(dt*dt>spatial2,bitorder='little')
        future[i] = int.from_bytes(fut.tobytes(),'little') << (i+1)
    rhoh4=25.
    h2=sqrt(rhoh4/rho)
    # Sphere radius 3/4 and time span 1. See the explicit constants in the note.
    lam = sin(4/3)/(4/3)
    assert lam>.72 and (4/3)**2/(3*lam**2)<1.2 and pi*lam/6>.37
    p,tab,stats=estimate(future,rho,h2,.37,1.2,1,1)
    m = sum(map(len,tab.values()))
    excess = gap = 0.
    accum = np.zeros(5)
    pos = np.zeros(5,dtype=np.int64)
    seen = np.zeros(5,dtype=np.int64)
    for i,row in tab.items():
        j = np.fromiter(bits(future[i]),dtype=np.int64)
        if not len(j):
            assert not row
            continue
        dr = abs(z[j]-z[i])
        dr = np.minimum(dr,length-dr)
        s2 = (t[j]-t[i])**2-dr**2-(R*np.arccos(np.clip(y[j]@y[i],-1,1)))**2
        s = np.sqrt(np.maximum(s2,0))
        fit = np.array([row.get(k,0) for k in j])
        assert (fit>0).sum()==len(row)
        excess=max(excess,float(np.max(fit-s)))
        gap=max(gap,float(np.max(s-fit)))
        idx=np.minimum(4,(5*s).astype(int))
        accum+=np.bincount(idx,fit,minlength=5)
        pos+=np.bincount(idx,(fit>0).astype(int),minlength=5).astype(int)
        seen+=np.bincount(idx,minlength=5)
    assert seen.sum()==stats[0] and pos.sum()==m
    assert excess<1e-10 and m>0
    print('seed',seed,'density',rho,'n',n,'rho*h^4',rhoh4)
    print('Upper bound on probability of any overestimate from the count event %.9f' % (
          4*(rho*volume)**2*exp(-rhoh4)))
    print('comparable pairs %d, positive edges %d, improved by paths %d'%stats)
    print('positive estimates',m,'max overstatement %.9f, max deficit %.9f'%(excess,gap))
    print('true time bins width .2, columns are comparable count, positive output count, mean output')
    for i in range(5):
        print(i,seen[i],pos[i],'%.8f'%(accum[i]/max(1,seen[i])))


if __name__=='__main__':
    test_order()
    slab()
