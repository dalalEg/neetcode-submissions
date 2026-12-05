class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        vert = set()
        nei = {}

        for i, (a, b) in enumerate(equations):
            vert.add(a)
            vert.add(b)

            if a not in nei:
                nei[a] = []
            if b not in nei:
                nei[b] = []

            nei[a].append((b, values[i]))
            nei[b].append((a, 1 / values[i]))

        res = []
        def dfs(a, b):  
            visited = set()

            def search(cur, target, value):
                if cur in visited:
                    return -1.0

                visited.add(cur)

                if cur == target:
                    return value

                for nei_node, weight in nei[cur]:
                    res = search(nei_node, target, value * weight)
                    if res != -1.0:
                        return res

                return -1.0

            return search(a, b, 1.0)

        for a, b in queries:
            if a not in vert or b not in vert:
                res.append(-1.0)
            elif a == b:
                res.append(1.0)
            else:
                res.append(dfs(a, b))

        return res