class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n==1:
            return [0]
        adj=[[] for _ in range(n)]
        degree=[0]*n
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
            degree[a]+=1
            degree[b]+=1
        q=deque()
        for i in range(n):
            if degree[i]==1:
               q.append(i)

        while q:
            if n<=2:
                return list(q)
            s=len(q)
            for _ in range(s):
                n=n-1
                curr=q.popleft()
                for a in adj[curr]:
                    degree[a]-=1
                    if degree[a]==1:
                        q.append(a)
