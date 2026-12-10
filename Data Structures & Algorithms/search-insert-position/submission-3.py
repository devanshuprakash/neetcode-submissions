class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left=0
        right=len(nums)-1
        ans=0
        if target<=nums[0]:
            return 0
        while(left<=right):
            m=(left+right)//2
            if nums[m]==target:
                return m
            if nums[m]<target:
                print(nums[m],m)
                left=m+1
                ans=m
            else:
                right=m-1
        return ans+1




        