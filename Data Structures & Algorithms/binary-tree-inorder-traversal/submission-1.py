# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        lst = []
        self.inOrderTraversalFunction(root, lst)

        return lst


    def inOrderTraversalFunction(self, node: TreeNode, l: list):
        if not node:
            return

        self.inOrderTraversalFunction(node.left, l)
        l.append(node.val)
        self.inOrderTraversalFunction(node.right, l)
