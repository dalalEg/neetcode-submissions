class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        n=len(nums)
        nums.sort()
        memo = { 0 : 1 }
        def dfs (total):
            if total in memo:
                return memo[total]
            res =0
            for i in range(n):
                if total < nums[i]:
                    break
                res+= dfs(total-nums[i])
            memo[total]=res
            return res
        return dfs(target)