class Solution:
    def mySqrt(self, x: int) -> int:
        left=0
        right=(2**30)+1
        while(left<=right):
            mid=(left+right)//2
            if (mid*mid)==x:
                return mid
            elif ((mid+1)*(mid+1))>x and ((mid)*(mid))<x:
                return mid
            elif (mid*mid)>x:
                right=mid-1
            else:
                left=mid+1



        