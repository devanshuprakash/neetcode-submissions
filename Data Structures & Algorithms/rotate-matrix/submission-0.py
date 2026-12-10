class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n=len(matrix)
        m=len(matrix[0])

        for i in range(n-1):
            for j in range(i+1,m):
                temp=matrix[i][j]
                matrix[i][j]=matrix[j][i]
                matrix[j][i]=temp
        start=0
        end=m-1
        while (start<end):
            for j in range(n):
                temp=matrix[j][start]
                matrix[j][start]=matrix[j][end]
                matrix[j][end]=temp
            start+=1
            end-=1



        