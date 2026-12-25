# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.pre_idx = 0
        inorder_hm = {k:v for v, k in enumerate(inorder)}
        
        def dfs(l, r):
            if l > r:
                return

           
            root = TreeNode(preorder[self.pre_idx])
            self.pre_idx += 1
            root_idx = inorder_hm[root.val]
            root.left = dfs(l, root_idx-1)
            root.right = dfs(root_idx+1, r)

            return root

        return dfs(0, len(inorder)-1)