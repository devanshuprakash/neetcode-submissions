class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        p=[]
        ans=[]
        def solve(curr,nums,n,p):
            if curr==n:
                ans.append(p.copy())
                return
            p.append(nums[curr])
            solve(curr+1,nums,n,p)
            p.pop()

            solve(curr+1,nums,n,p)
        solve(0,nums,n,p)
        return ans



        