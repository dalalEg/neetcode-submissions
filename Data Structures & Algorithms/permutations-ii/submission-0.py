class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        n= len(nums)
        res=[]
        nums.sort()
        used=[False]*(n+1)
        def permutation(curr):
            print(curr)
            if len(curr)==n :
                res.append(curr.copy())
                return
            for i in range(n):
                if used[i]  or (i >0  and nums[i]==nums[i-1]) and used[i-1]==False:
                    continue
                used[i]=True
                curr.append(nums[i])
                permutation(curr)
                curr.pop()
                used[i]=False
        permutation([])
        return res

