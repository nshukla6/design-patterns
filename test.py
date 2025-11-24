arr = [2,5,9,10,12,15,20]


def pp(arr,index,target):
    if arr[index]<=target:
        return True
    return False



def bsearch(arr,target):
    lo = 0
    hi = len(arr)-1

    while lo<=hi:
        mid = (lo+hi)//2

        if pp(arr,mid,target):
            lo = mid+1
        else:
            hi = mid-1
    return lo-1

ans = bsearch(arr,1)
print(ans)


































adj_list = {
    0: [2],
    1: [2,4],
    2:[3],
    3:[5],
    4:[5],
    5:[],
}

from collections import deque
def topo_sort(graph):
    N = len(graph)
    indegree = [0]*N

    for v in graph:
        for u in graph[v]:
            indegree[u]+=1
    queue = deque()
    ans = []
    for index,degree in enumerate(indegree):
        if degree == 0:
            queue.append(index)

    while queue:

        node = queue.popleft()
        ans.append(node)

        for vertex in graph[node]:
            indegree[vertex]-=1
            if indegree[vertex]==0:
                queue.append(vertex)


    return ans



graph = {
    "a": ["b","c"],
    "b": ["d"],
    "c": ["e"],
    "d": ["f"],
    "e": [ ],
    "f": [ ],
}

def _dfs(adj_list,node,visited):
    stack = [node]
    visited.add(node)

    while stack:
        vertex = stack.pop()
        print(vertex)
        for nbr in adj_list[vertex]:
            if nbr not in visited:
                visited.add(nbr)
                stack.append(nbr)


def _dfs2(adj_list,node,visited,paren):
    print(node)
    visited.add(node)
    paren.append(f"({node}")
    for nbr in adj_list[node]:
        if nbr not in visited:
            _dfs2(adj_list,nbr,visited,paren)
    paren.append(f"{node})")


def dfs(adj_list):

    visited = set()
    paren=[]
    for node in adj_list:
        if node not in visited:
            _dfs2(adj_list,node,visited,paren)
    print(paren)


# BFS

def _bfs(graph,node,visited,distance,parent,edges):
    queue = deque([node])
    visited.add(node)
    while queue:

        vertex = queue.popleft()

        for nbr in graph[vertex]:
            edges.append([vertex,nbr])
            if nbr not in visited:
                visited.add(nbr)
                distance[nbr]=distance[vertex]+1
                parent[nbr]=vertex
                queue.append(nbr)


def bfs(graph):
    visited = set()
    distance={}
    parent={}
    edges = []
    for node in graph:
        if node not in visited:
            distance[node]=0
            parent[node]=""
            _bfs(graph,node,visited,distance,parent,edges)
    print(distance,parent,edges)


# 4 variants of sliding window
# Book 2 page 483
from collections import deque

def get_min(arr,k):
    queue = deque()
    ans = []

    for i in range(k):
        while queue and queue[-1]>arr[i]:
            queue.pop()

        queue.append(arr[i])

    ans.append((queue[0]))

    for i in range(k,len(arr)):
        out_num = arr[i-k]
        in_num = arr[i]

        if out_num == queue[0]:
            queue.popleft()

        while queue and queue[-1]>in_num:
            queue.pop()

        queue.append(in_num)

        ans.append((queue[0]))
    return ans

def max_sum(arr,k):
    window_sum = 0
    for i in range(k):
        window_sum+=arr[i]
    max_sum = window_sum

    for j in range(k,len(arr)):
        window_sum = window_sum-arr[j-k]+arr[j]
        max_sum = max(max_sum,window_sum)

    return max_sum

def sol2(arr,target):
    left=0
    total = 0
    min_size = float("inf")

    for right in range(len(arr)):
        total += arr[right]
        while total>=target:
            min_size = min(min_size,right-left+1)
            total -= arr[left]
            left+=1
    return 0 if min_size==float("inf") else min_size


def add_and_check(dct,arr,right,k):
    val = arr[right]
    if val in dct:
        dct[val]+=1
    else:
        dct[val]=1
    for i in range(1,k+1):
        if dct[i]<1:
            return False
    return True

def sol(arr,k):
    dct = {i:0 for i in range(1,k+1)}
    left = 0
    min_size = float("inf")

    for right in range(len(arr)):

        while add_and_check(dct,arr,right,k):
            min_size = min(min_size,right-left+1)
            dct[arr[left]]-=1
            left += 1
    return 0 if min_size==float("inf") else min_size


