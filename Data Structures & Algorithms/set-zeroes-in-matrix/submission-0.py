class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        col=[]
        row=[]
        m=len(matrix[0])
        n=len(matrix)
        for i in range(n):
            for j in range(m):
                if matrix[i][j]==0:
                    row.append(i)
                    col.append(j)
        
        for j in col:
            for i in range(n):
                    matrix[i][j]=0
        
        for i in row:
            for j in range(m):
                    matrix[i][j]=0
        