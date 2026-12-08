class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for s, e in intervals:
            # current interval comes before newInterval
            if e < newInterval[0]:
                res.append([s, e])

            # current interval comes after newInterval
            elif s > newInterval[1]:
                res.append(newInterval)
                newInterval = [s, e]

            # overlap -> merge into newInterval
            else:
                newInterval = [
                    min(newInterval[0], s),
                    max(newInterval[1], e)
                ]

        res.append(newInterval)
        return res