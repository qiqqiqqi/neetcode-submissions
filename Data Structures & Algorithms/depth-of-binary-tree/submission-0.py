# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    max_depth,depth=0,0
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        if not root: 
            self.max_depth=max(self.max_depth,self.depth)
            # self.depth=1
            return 0

        self.depth+=1    
        self.maxDepth(root.left)

        self.maxDepth(root.right)
        self.depth-=1    

        return self.max_depth