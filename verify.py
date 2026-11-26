"""Exact combinatorial and block-flip example checks, not a proof by sampling."""
from fractions import Fraction as F
from itertools import accumulate

def partitions(n,k,cap=None):
    if not n:
        yield ()
    else:
        for s in range(min(n,k,cap or n),0,-1):
            for rest in partitions(n-s,k,s):
                yield (s,)+rest

def packed(n,k):
    q,r=divmod(n,k)
    return (k,)*q+((r,) if r else ())

def compare(n,k):
    top=packed(n,k); checks=0
    for p in partitions(n,k):
        a=list(accumulate(top+(0,)*(len(p)-len(top))))
        b=list(accumulate(p))
        if any(x<y for x,y in zip(a,b)) or a[-1]!=n:
            raise ArithmeticError((n,k,p))
        checks+=1
    return checks

def example(active, expected):
    # H=sum X_block; acting once on |00000> gives one orthogonal state per block.
    N=5; masks=[3,12,16][:active]; vacuum=0; target=(1<<N)-1
    Hpsi={vacuum^mask:1 for mask in masks}
    var=sum(c*c for c in Hpsi.values())-Hpsi.get(vacuum,0)**2
    # At t=pi/4, each active block contributes (I-i X_block)/sqrt(2).
    weights={}
    for pattern in range(1<<active):
        word=0
        for i,mask in enumerate(masks):
            if pattern>>i&1:
                word^=mask
        if word in weights:
            raise ArithmeticError("coincident product branches")
        weights[word]=F(1,1<<active)
    w=sum(p*j.bit_count() for j,p in weights.items())
    result=var,w,weights.get(target,F(0))
    assert result==expected and sum(weights.values())==1
    return result

if __name__=='__main__':
    count=sum(compare(n,k) for n in range(1,13) for k in range(1,n+1))
    a=example(2,(2,F(2),F(0)))
    b=example(3,(3,F(5,2),F(1,8)))
    print(f"{count} partition-prefix checks. At pi/4 (variance, charge, fidelity): {a}; {b}.")
