# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # BFS really fits in this scenario.

        # the idea would be for each level traversal we would append the rightmost side of the queue to the answer List

        queue = deque()

        if root:
            queue.append(root)

        ans = []

        while len(queue) > 0:
            ans.append(queue[-1].val)

            for i in range(len(queue)):
                curr = queue.popleft()

                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
        
        return ans