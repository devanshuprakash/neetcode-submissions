class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans=[]
        p=[]
        def solve(curr,nums,p,s,target):
            if s>target:
                return
            if s==target:
                ans.append(p.copy())
                return
            if curr==len(nums):
                return
            p.append(nums[curr])
            solve(curr,nums,p,s+nums[curr],target)
            p.pop()

            solve(curr+1,nums,p,s,target)

        solve(0,nums,p,0,target)
        return ans
        