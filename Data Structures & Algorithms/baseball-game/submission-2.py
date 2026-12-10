class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans=0
        v=[]
        n=len(operations)
        prev=0
        for i in range(n):
            if operations[i]=='D':
                v.append(v[-1]*2)
            elif operations[i]=='C':
                v.pop()
            elif operations[i]=='+':
                v.append(v[-1]+v[-2])
            else:
                v.append(int(operations[i]))

        return sum(v)