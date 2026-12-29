# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        self.best = 0
        depth = self.treeDepth(root)
        return self.best

    def treeDepth(self, root):
        if root is None:
            return 0
        bestL = self.treeDepth(root.left)
        bestR = self.treeDepth(root.right)
        self.best = max(bestL + bestR, self.best)
        return 1 + max(bestL, bestR)
        