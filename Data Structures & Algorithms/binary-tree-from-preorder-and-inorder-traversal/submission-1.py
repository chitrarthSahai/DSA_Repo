# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # In the previous solution we for each root node we looked into the inorder array for it's index, this takes O(n) time to lookup. We can optimize this by maintaining an hashmap of inorder array with indices and then use that for lookup in O(1) time.

        #We can also create an pointer for preorder index and bump it as we process each root node.

        #Algorithm-
        # Create a hashmap enumerating inorder array values and indices.
        # Maintain a global index for preorder starting at 0, preorder gives us the current root in every recursive call so we can use that to create TreeNode and increment the pointer.
        # Write a function dfs(l,r), where l and r are bounds of the current inorder range [l,r]. This is what we will call recursivelt to split the inorder into left and right subtree for a given root.
        # If l > r, return None, base case
        #Get the root from preorder and increment the global index
        #Find the root's value in the hashmap and get the mid index.
        #Recursively call dfs(l, mid - 1) for left subtree, dfs(mid+1, r) for right subtree.
        #return the root node

        hashmap = {val: idx for idx, val in enumerate(inorder)}

        pre_Idx = 0

        def dfs(l, r):
            if l > r:
                return None

            nonlocal pre_Idx
            root_val = preorder[pre_Idx]
            pre_Idx += 1
            root = TreeNode(root_val)

            mid = hashmap[root_val]

            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)

            return root

        return dfs(0, len(inorder) - 1)

