class TreeNode:
    def __init__(self, key: int, val: int, left = None, right = None) -> None:
        self.key = key
        self.val = val
        self.left = left
        self.right = right

class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        node = TreeNode(key, val)

        if not self.root:
            self.root = node
            return

        curr = self.root

        while curr:
            if key < curr.key:
                if curr.left is None:
                    curr.left = node
                    return
                curr = curr.left
            elif key > curr.key:
                if curr.right is None:
                    curr.right = node
                    return
                curr = curr.right
            else:
                curr.val = val
                return

        

    def get(self, key: int) -> int:

        curr = self.root

        while curr:
            if key < curr.key:
                curr = curr.left
            elif key > curr.key:
                curr = curr.right
            else:
                return curr.val

        return -1


    def getMin(self) -> int:

        curr = self.root

        if curr is None:
            return -1

        while curr and curr.left:
            curr = curr.left

        return curr.val


    def getMax(self) -> int:

        curr = self.root

        if curr is None:
            return -1

        while curr and curr.right:
            curr = curr.right

        return curr.val


    def remove(self, key: int) -> None:

        curr = self.root

        parent = None

        while curr:
            if key < curr.key:
                parent = curr
                curr = curr.left
            elif key > curr.key:
                parent = curr
                curr = curr.right
            else:
                #Node is found
                #Case 1: no child of node to be removed
                if not curr.left and not curr.right:
                    if parent is None:
                        self.root = None
                    elif parent.left == curr:
                        parent.left = None
                    else:
                        parent.right = None
                    return
                #Case 2: when there is exactly one child
                elif not curr.left or not curr.right:
                    child = curr.left if curr.left else curr.right
                    if parent is None:
                        self.root = child
                    elif parent.left == curr:
                        parent.left = child
                    else:
                        parent.right = child
                    return
                #Case 3: when the node to be removed has both childs, we need to find the inorder successor from the right subtree of current node to be removed
                else:
                    successor_parent = curr
                    successor = curr.right

                    while successor.left:
                        successor_parent = successor
                        successor = successor.left

                    #After above loop we will find the minimum on the right subtree of the node to be removed i.e. curr, we simply update the curr
                    curr.key = successor.key
                    curr.val = successor.val

                    #Delete the successor where it was found.
                    if successor_parent.left == successor:
                        successor_parent.left = successor.right
                    else:
                        successor_parent.right = successor.right
                    return
        return

    def getInorderKeys(self) -> List[int]:
        curr = self.root
        ans = []
        stack = []

        while stack or curr:
            while curr:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()
            ans.append(curr.key)
            curr = curr.right

        return ans