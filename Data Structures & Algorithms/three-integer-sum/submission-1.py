class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        print(nums)
        ans=[]
        for i in range(len(nums)):
            left=i+1
            right=len(nums)-1
            while(left<right):
                if nums[left]+nums[right]==(-nums[i]):
                    if([nums[i],nums[left],nums[right]]) not in ans:
                        ans.append([nums[i],nums[left],nums[right]])
                if nums[left]+nums[right] > (-nums[i]):
                    right-=1
                else:
                    left+=1
        return ans

        