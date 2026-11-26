# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        isSame = True

        def dfs_preorder(p: TreeNode | None, q: TreeNode | None):
            nonlocal isSame
            if (p is None and q is not None) or (p is not None and q is None):
                isSame = False
                return

            if p is None or q is None:
                return
            
            if p.val != q.val:
                isSame = False
                return
            
            dfs_preorder(p.left, q.left)
            dfs_preorder(p.right, q.right)

        dfs_preorder(p, q)

        return isSame

def main():
    p1 = TreeNode(1) 
    p2 = TreeNode(2)
    p3 = TreeNode(3)
    q1 = TreeNode(1) 
    q2 = TreeNode(2)
    q3 = TreeNode(3)
    p1.left = p2
    p1.right = p3
    q1.left = q2
    q1.right = q3

    solution = Solution()
    print(solution.isSameTree(p1, q1))

if __name__ == "__main__":
    main()

"""
Given the roots of two binary trees p and q, write a function to check if they are the same or not.

Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.



Example 1:

Input: p = [1,2,3], q = [1,2,3]
Output: true

Example 2:

Input: p = [1,2], q = [1,null,2]
Output: false

Example 3:

Input: p = [1,2,1], q = [1,1,2]
Output: false



Constraints:

- The number of nodes in both trees is in the range [0, 100].
- -10^4 <= Node.val <= 10^4
"""