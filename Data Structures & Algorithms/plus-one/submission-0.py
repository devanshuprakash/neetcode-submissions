class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=len(digits)
        carry=0
        ans=[]
        d=digits[-1]+1
        if d<10:
            digits[-1]=d
        else:
            carry=1
            digits[-1]=d%10
        for i in range(n-2,-1,-1):
            d=digits[i]+carry
            if d>=10:
                digits[i]=d%10
                carry=1
            else:
                digits[i]=d%10
                carry=0
        if carry==1:
            digits.insert(0, 1)
        return digits




        