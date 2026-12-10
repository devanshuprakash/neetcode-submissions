# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res=[]
        def no(root):
            if root is None:
                return 
            no(root.left)
            no(root.right)
            res.append(root.val)
        no(root)
        return res