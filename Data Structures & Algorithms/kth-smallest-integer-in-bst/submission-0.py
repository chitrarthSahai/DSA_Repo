# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # A local counter to only dive upto k elements of the BST
        cnt = 0

        # DFS function
        def dfs(node):
            #Get the outer count
            nonlocal cnt

            #Base case for leaf nodes
            if not node:
                return None

            # The left subtree will have the smallest elements of BST, so traverse left and store it in res
            res = dfs(node.left)
            #If res is not none, keep returning res as we escape out of recursion
            if res is not None:
                return res
            #Increment count as we start escaping out from leaf to root
            cnt += 1
            #If we reach k, we reached the kth smallest element return that
            if cnt == k:
                return node.val

            #The right subtree of a node might also have elements smaller than the parents above it, so traverse that as well
            return dfs(node.right)
            

        return dfs(root)