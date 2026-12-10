class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        path=[]
        ans=[]
        def solve(i,j,n,path):
            if i==n and j==n:
                k=path.copy()
                ans.append("".join(k))
                return
            if i>n or j>n:
                return
            path.append("(")
            solve(i+1,j,n,path)
            path.pop()

            if i>j:
                path.append(")")
                solve(i,j+1,n,path)
                path.pop()
        solve(0,0,n,path)
        return ans


            
        