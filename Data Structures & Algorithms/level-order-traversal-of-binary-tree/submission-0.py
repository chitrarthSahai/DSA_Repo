# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        # BFS or level order traversal is an algorithm that traverses the tree level by level, and not going deep into the subtrees like we saw with DFS.

        # The idea is to maintain both left and right children of a node, as we start from the root, into a data structure like queue. This enables you to visit/print the all the child of that level first before going deeper into the tree. Queue lets you maintain the order of the child nodes from left to right or right to left whichever way you choose.

        # we use a deque here to maintain FIFO
        queue = deque()
        
        #Add the root to start the traversal. e.g. 1
        if root:
            queue.append(root)

        lst = [] #answer list of list

        #while loop to end the traversal, the queue will be empty at the end. In the beginning the queue has root.
        while len(queue) > 0:
            innerList = []
            # loop through current items of the queue, that would be all the childs in the current level
            for i in range(len(queue)):
                #For beginning, pop 1, for next outer loop iteration, it the queue will have [2,3], so pop 2 and append it's childs, then pop 3 in this loop as well and append it's child.
                curr = queue.popleft()
                innerList.append(curr.val)

                #Add the childs of the element you just popped, becuase you check and add left before right, the queue maintains the sequence as you reach the child nodes and then it processes the child's children in the same fashion, maintaining the level's order from left to right. you can do from right to left as well.
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)

            lst.append(innerList)

        return lst

