class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0

        def search(node):
            if not node:
                return 0

            left = search(node.left)
            right = search(node.right)

            self.diameter = max(self.diameter, left + right)

            return 1 + max(left, right)

        search(root)
        return self.diameter