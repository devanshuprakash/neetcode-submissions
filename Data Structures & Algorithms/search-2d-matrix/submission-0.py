class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left=0
        right=len(matrix[0])-1
        top=0
        bottom=len(matrix)-1
        while top<=bottom:
            mid=(top+bottom)//2
            if matrix[mid][0]<= target <= matrix[mid][right]:
                while left<=right:
                    m=(left+right)//2
                    if matrix[mid][m]==target:
                        return True
                    if matrix[mid][m]<target:
                        left=m+1
                    else:
                        right=m-1
            if matrix[mid][0]>target:
                bottom=mid-1
            else:
                top=mid+1
        return False
            

