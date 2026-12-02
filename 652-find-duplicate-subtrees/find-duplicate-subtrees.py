# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDuplicateSubtrees(self, root: TreeNode | None) -> list[TreeNode | None]:
        result = []
        dict = {}

        def dfs(root):
            if not root:
                return '#'

            left = dfs(root.left)
            right = dfs(root.right)

            subtree = f'{root.val},{left},{right}'
            
            
            dict[subtree] = dict.get(subtree, 0) + 1

            if dict[subtree] == 2:
                result.append(root)

            return subtree

        dfs(root)

        return result