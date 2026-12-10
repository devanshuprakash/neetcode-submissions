class Solution:
    m = {}
    def climbStairs(self, n: int) -> int:
        if (n==0):
            m[0]=0
            return self.m[0]
        if(n==1):
            self.m[1]=1
            return self.m[1]
        if(n==2):
            self.m[2]=2
            return self.m[2]
        if n in self.m:
            return self.m[n]
        else:
            self.m[n]=self.climbStairs(n-1)+self.climbStairs(n-2)
        return self.m[n]
        