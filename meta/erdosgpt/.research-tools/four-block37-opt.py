from pathlib import Path
import sys, os, math, runpy, functools
import numpy as np
from math import log
tools=runpy.run_path('../../erdos-0930-four-term-square-products/research/prime-class-check.py')
BOUND=2**20
n=37
ln2=log(2)
bins=500
hist=np.zeros(55*bins)
def add(x,w):
    i=int(log(x)/ln2*bins)
    if i<len(hist):hist[i]+=w
for p in tools['primes_through'](BOUND):
    for f,mult in tools['residue_degrees'](p,n):
        size=p**f
        if size>BOUND:continue
        val=size
        while val<=BOUND:
            add(val,mult*log(size)/(val+1))
            val*=size
x=(np.arange(len(hist))+.5)/bins
hist[20*bins:]=ln2/bins
def approx(logcap,nt):
    # g values at integer shifts; linear interpolation. The prime sum and the archimedean loss are quadratic forms in the profile.
    b=x<nt
    H=hist[b]*np.where(x[b]<logcap/ln2,1,-1)
    ix=np.floor(x[b]).astype(int)
    u=x[b]-ix
    wc=np.bincount(ix,weights=H*(1-u),minlength=nt+1)+np.bincount(ix+1,weights=H*u,minlength=nt+1)
    wc*=4/n
    # arch loss = A*(g_0-g_1)+... via bounds in class29-31.md
    k=np.arange(1,100,2).reshape((-1,1))
    r=np.arange(nt).reshape((1,-1))
    W=(2*((1-2.**(-k))*2.**(-k*r)/k**2).sum(axis=0)+(1/n)*2.**(-r[0]))/ln2
    wc[:nt]-=W
    wc[1:]+=W
    i,j=np.indices((nt,nt))
    A=wc[np.abs(i-j)]*np.where(i==j,1,.5)
    eig,vec=np.linalg.eigh(A)
    val=eig[-1]+.57721566+log(4*math.pi)+1/n-log(n*2**(36/37))
    return val, vec[:,-1]*np.sign(vec[nt//2,-1])
for cap in (5*10**6,10**7,15*10**6,20*10**6,25*10**6,32*10**6,40*10**6,50*10**6,75*10**6,10**8):
    choices=[]
    for nt in range(27,48):
        v,vec=approx(log(cap),nt)
        if min(vec)>0: choices.append((v,nt,vec))
    v,nt,vec=max(choices,key=lambda q:q[0])
    print(cap, nt, round(v,5),np.rint(40*vec/vec.max()).astype(int).tolist())
