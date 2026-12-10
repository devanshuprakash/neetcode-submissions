class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ans=float('-inf')
        k=0
        for i in range(len(nums)):
            k+=nums[i]
            if(k>ans):
                ans=k
            if k<0:
                k=0
        return ans