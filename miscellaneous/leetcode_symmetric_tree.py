# from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def is_mirror(a, b):
            if not a or not b:
                return a is None and b is None
            return (
                a.val == b.val
                and is_mirror(a.left, b.right)
                and is_mirror(a.right, b.left)
            )

        return is_mirror(root.left, root.right)


# def dfs_preorder(root, mirrored=False):
#     result = []

#     def dfs_preorder(node):
#         if node is None:
#             result.append(None)
#             return
        
#         result.append(node.val)

#         if mirrored:
#             dfs_preorder(node.right)
#             dfs_preorder(node.left)
#         else:
#             dfs_preorder(node.left)
#             dfs_preorder(node.right)

#     dfs_preorder(root)
#     return result


# def isPalindrome(dq: deque) -> bool:
#     for i in range(0, len(dq)//2):
#         if dq[i] != dq[len(dq) - 1 - i]:
#             return False

#     return True

# class Solution:
#     def _isSymmetric(self, root: TreeNode | None) -> bool:
#         left = dfs_preorder(root.left, False)
#         right = dfs_preorder(root.right, True)

#         print(left)
#         print(right)

#         if len(left) != len(right):
#             return False
         
#         dq = deque([root.val])
#         for i in range(0, len(left)):
#             dq.appendleft(left[i])
#             dq.append(right[i])

#         print(dq)

#         return isPalindrome(dq)
    

def main():
    n7 = TreeNode(3)
    n6 = TreeNode(4)
    n5 = TreeNode(4)
    n4 = TreeNode(3)
    n3 = TreeNode(2, n6, n7)
    n2 = TreeNode(2, n4, n5)
    root = TreeNode(1, n2, n3)

    solution = Solution()
    print(solution.isSymmetric(root))


if __name__ == "__main__":
    main()


"""
Given the root of a binary tree, check whether it is a mirror of itself (i.e., symmetric around its center).



Example 1:

Input: root = [1,2,2,3,4,4,3]
Output: true

Example 2:

Input: root = [1,2,2,null,3,null,3]
Output: false



Constraints:

- The number of nodes in the tree is in the range [1, 1000].
- -100 <= Node.val <= 100



Follow up: Could you solve it both recursively and iteratively?
"""