class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)
        maxl=[0]*n
        maxr=[0]*n
        mr=height[n-1]
        ml=height[0]
        for i in range(n-1,-1,-1):
            if height[i]>=mr:
                mr=height[i]
                maxr[i]=mr
            else:
                maxr[i]=mr
            
        for j in range(0,n):
            if height[j]>=ml:
                ml=height[j]
                maxl[j]=ml
            else:
                maxl[j]=ml

        ans=0

        for i in range(n):
            if height[i]<maxl[i]  and height[i]<maxr[i]:
                k=min(maxl[i],maxr[i])
                ans+=(k-height[i])
            else:
                continue
        return ans



            




        return 123
        