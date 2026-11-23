# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        inorder = []
        curr = root
        stack = []

        while stack or curr:
            while curr:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()
            inorder.append(curr.val)

            curr = curr.right

        return inorder

    def inorderTraversal_recursion(self, root: TreeNode | None) -> list[int]:
        inorder = []

        def dfs_inorder(node):
            if node is None:
                return
            dfs_inorder(node.left)
            inorder.append(node.val)
            dfs_inorder(node.right)

        dfs_inorder(root)
        return inorder
        

def main():
    n3 = TreeNode(3)
    n2 = TreeNode(2, n3, None)
    n1 = TreeNode(1, None, n2)

    solution = Solution()
    print(solution.inorderTraversal(n1))
    print(solution.inorderTraversal_recursion(n1))

if __name__ == "__main__":
    main()

"""
Given the root of a binary tree, return the inorder traversal of its nodes' values.



Example 1:

Input: root = [1,null,2,3]

Output: [1,3,2]

Explanation:

Example 2:

Input: root = [1,2,3,4,5,null,8,null,null,6,7,9]

Output: [4,2,6,5,7,1,3,9,8]

Explanation:

Example 3:

Input: root = []

Output: []

Example 4:

Input: root = [1]

Output: [1]



Constraints:

- The number of nodes in the tree is in the range [0, 100].
- -100 <= Node.val <= 100



Follow up: Recursive solution is trivial, could you do it iteratively?
"""