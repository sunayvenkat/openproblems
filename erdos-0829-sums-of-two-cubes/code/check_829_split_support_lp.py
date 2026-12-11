import itertools, math, sys
import numpy as np
from scipy.optimize import linprog
h=int(sys.argv[1]); EPS=1e-6
subs=[s for r in range(1,h+1) for s in itertools.combinations(range(h),r)]
def feasible(F,c3):
    # vars y_0..y_{h-1}, w ; L = sum y + w + lc ; lc=log c3
    lc=math.log(c3); n=h+1; A=[];b=[]
    for S in F:
        # 3(lc+sum_S y) - 2L < 0  ->  3 sum_S y - 2 sum y - 2w <= 2lc - 3lc - EPS
        row=[(3 if i in S else 0)-2 for i in range(h)]+[-2]
        A.append(row); b.append(2*lc-3*lc-EPS)
        # 3(lc+sum_S y) - 2L >= -log4 + EPS
        A.append([-v for v in row]); b.append(math.log(4)-(2*lc-3*lc)-EPS)
    bounds=[(math.log(7),None)]*h+[(math.log(3) if c3==3 else 0,None)]
    r=linprog(np.zeros(n),A_ub=A,b_ub=b,bounds=bounds,method='highs')
    return r.status==0
best=[0,None]
def dfs(F,start,c3):
    if len(F)>best[0]: best[0]=len(F); best[1]=(list(F),c3)
    for k in range(start,len(subs)):
        if len(F)+len(subs)-k<=best[0]: return
        G=F+[subs[k]]
        if feasible(G,c3): dfs(G,k+1,c3)
for c3 in (1,3):
    best=[0,None]; dfs([],0,c3)
    print('h',h,'c3',c3,'max family',best[0],best[1][0])
