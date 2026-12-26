from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        res = []
        level = [root]

        while level:
            next_level = []
            for node in level:
                if node is None:
                    res.append("N")
                else:
                    res.append(str(node.val))
                    next_level.append(node.left)
                    next_level.append(node.right)
            level = next_level
        return ",".join(res)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        arr = data.split(",")

        if len(arr) == 1:
            return
        
        root = TreeNode(val=int(arr[0]))
        queue = deque([root])

        idx = 1
        while queue:
            node = queue.popleft()

            if arr[idx] != "N":
                node.left = TreeNode(int(arr[idx]))
                queue.append(node.left)
            if arr[idx+1] != "N":
                node.right = TreeNode(val=int(arr[idx+1]))
                queue.append(node.right)
            idx+=2

        return root