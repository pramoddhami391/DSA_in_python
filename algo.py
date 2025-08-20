import math
from queue import PriorityQueue
g={
    's':{'t':10, 'y':5},
    't':{'x':1, 'y':2},
    'x':{'z':4},
    'y':{'t':3,'x':9,'z':2},
    'z':{'s':7,'x':6}

}

def DJ(g,source):
    cost={}
    prev={}
    for vertex in g.keys():
        cost[vertex]=math.inf
        prev[vertex]=" "
    cost[source]=0
    visited=list()#to keep track of visited vertices
    PQ=PriorityQueue()
    for vertex in g.keys():
        PQ.put((cost[vertex],vertex))
    #repeat until all vertices are visited
    while(len(visited)!=len(g.keys())):
        _,currentVertex =PQ.get() #unpack tuple
        visited.append(currentVertex)#add current vertex to visited 
        for chimeki in g[currentVertex].keys():
            if chimeki not in visited:
                if cost[chimeki]>cost[currentVertex]+g[currentVertex][chimeki]:
                    cost[chimeki]=cost[currentVertex]+g[currentVertex][chimeki]
                    prev[chimeki]=currentVertex
                    PQ.put((cost[chimeki],chimeki))
    return cost,prev

def reconstruct_path(prev,vertex):
    path=vertex
    while prev[vertex]!=" ":
        path=prev[vertex]+'->'+path
        vertex=prev[vertex]
    return path


   

source='s'
cost,prev=DJ(g,source)
for vertex in g.keys():
    print(f"From {source} to {vertex}, path is {reconstruct_path(prev,vertex)}")
    print(f"cost is {cost[vertex]}")
         
print(cost)
print(prev)

