class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows,cols=len(heights),len(heights[0])
        visit = set()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        pq=[[0,0,0]]
        while pq:
            diff, i ,j =heapq.heappop(pq)
            if (i,j) in visit:
                continue
            visit.add((i,j))
            if (i,j) == (rows-1,cols-1):
                return diff
            for dr,dc in directions:
                nr,nc=i+dr,j+dc
                if nc<0 or nr<0 or nc>=cols or nr >=rows or (nr,nc) in visit:
                    continue
                nd=max(diff,abs(heights[i][j]-heights[nr][nc]))
                heapq.heappush(pq,[nd,nr,nc])
        return -1