
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj=[[] for _ in range(numCourses)]
        in_degree=[0]*numCourses
        for  prerequisite in prerequisites:
            adj[prerequisite[0]].append(prerequisite[1])
            in_degree[prerequisite[1]]+=1
        q=deque()
        for i in range(numCourses):
            if in_degree[i]==0:
                q.append(i)
        prereq=[set() for _ in range(numCourses)]
        while len(q):
            node=q.popleft()
            for nei in adj[node]:
                prereq[nei].add(node)
                prereq[nei].update(prereq[node])
                in_degree[nei]-=1
                if in_degree[nei]==0:
                    q.append(nei)
        return [u in prereq[v] for u,v in queries]

