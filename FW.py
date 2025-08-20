import math
from pprint import pprint

g=[
    [0,10,math.inf,5,math.inf],
    [math.inf,0,1,2,math.inf],
    [math.inf,math.inf,0,math.inf,4],
    [math.inf,3,9,0,2],
    [7,math.inf,6,math.inf,0],

]
def FloydWarshall(W):
    n=len(W)
    D={}
    prev={}
    D[0]=W
    
    for k in range(1,n+1):
        D[k]=D[k-1]
        prev[k]=prev[k-1]
        for i in range(n):
            for j in range(n):
                D[k][i][j]=min(D[k-1][i][j],D[k-1][i][k] + D[k-1][k][j])

        
    return D[k]
ans=FloydWarshall(W=g)
pprint(ans)