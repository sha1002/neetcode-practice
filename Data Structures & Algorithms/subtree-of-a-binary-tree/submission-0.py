class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # An empty subRoot is technically a subtree of anything
        if not subRoot:
            return True
        # If main root is empty but subRoot isn't, can't be a match
        if not root:
            return False

        # Check if the trees starting at the current node are identical
        if self.isSameTree(root, subRoot):
            return True

        # Otherwise, check the left and right children
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    # Helper function to check if two trees are exactly the same
    def isSameTree(self, s: Optional[TreeNode], t: Optional[TreeNode]) -> bool:
        if not s and not t:
            return True
        if not s or not t or s.val != t.val:
            return False

        return self.isSameTree(s.left, t.left) and self.isSameTree(s.right, t.right)