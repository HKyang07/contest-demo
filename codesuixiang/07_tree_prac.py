import collections
import heapq
import queue
import bisect
import itertools
import math
import functools
from typing import List, Dict, Optional
#import requests
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Tree_prac:

    def isSymmetric(self, root: TreeNode) -> bool:
        if not root:
            return True
        return self.compare(root.left, root.right)
    def compare(self, left, right):
        # 首先排除空节点的情况
        if left == None and right != None:
            return False
        elif left != None and right == None:
            return False
        elif left == None and right == None:
            return True
        # 排除了空节点，再排除数值不相同的情况
        elif left.val != right.val:
            return False
        # 此时就是：左右节点都不为空，且数值相同的情况
        # 此时才做递归，做下一层的判断
        outside = self.compare(left.left, right.right)  # 左子树：左、 右子树：右
        inside = self.compare(left.right, right.left)  # 左子树：右、 右子树：左
        isSame = outside and inside  # 左子树：中、 右子树：中 （逻辑处理）
        return isSame

    def maxdepth(self, root: TreeNode) -> int:
        if not root:
            return 0
        # leftheight = self.getdepth(node.left) #左
        # rightheight = self.getdepth(node.right) #右
        # height = 1 + max(leftheight, rightheight) #中
        # return height
        return 1 + max(self.maxdepth(root.left), self.maxdepth(root.right))

    def minDepth(self, root):
        if root is None:
            return 0
        # leftDepth = self.getDepth(node.left)  # 左
        # rightDepth = self.getDepth(node.right)  # 右
        # # 当一个左子树为空，右不为空，这时并不是最低点
        # if node.left is None and node.right is not None:
        #     return 1 + rightDepth
        # # 当一个右子树为空，左不为空，这时并不是最低点
        # if node.left is not None and node.right is None:
        #     return 1 + leftDepth
        # result = 1 + min(leftDepth, rightDepth)
        # return result
        if root.left is None and root.right is not None:
            return 1 + self.minDepth(root.right)
        if root.left is not None and root.right is None:
            return 1 + self.minDepth(root.left)
        return 1 + min(self.minDepth(root.left), self.minDepth(root.right))

    def countNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.get_hight(root) != -1
    def get_hight(self, node):
        if not node:
            return 0
        left = self.get_hight(node.left)
        right = self.get_hight(node.right)
        if left == -1 or right == -1 or abs(left - right) > 1:
            return -1
        return max(left, right) + 1

    def binaryTreePaths(self, root: TreeNode) -> List[str]:
        path = ''
        result = []
        if not root: return result
        self.traversal(root, path, result)
        return result
    def traversal(self, cur: TreeNode, path: str, result: List[str]) -> None:
        path += str(cur.val)
        # 若当前节点为leave，直接输出
        if not cur.left and not cur.right:
            result.append(path)
        if cur.left:
            # + '->' 是隐藏回溯
            self.traversal(cur.left, path + '->', result)
        if cur.right:
            self.traversal(cur.right, path + '->', result)

    def sumOfLeftLeaves(self, root):
        if root is None:
            return 0
        # if root.left is None and root.right is None:
        #     return 0
        # leftValue = self.sumOfLeftLeaves(root.left)  # 左
        # if root.left and not root.left.left and not root.left.right:  # 左子树是左叶子的情况
        #     leftValue = root.left.val
        # rightValue = self.sumOfLeftLeaves(root.right)  # 右
        # sum_val = leftValue + rightValue  # 中
        # return sum_val
        leftValue = 0
        if root.left is not None and root.left.left is None and root.left.right is None:
            leftValue = root.left.val
        return leftValue + self.sumOfLeftLeaves(root.left) + self.sumOfLeftLeaves(root.right)

    def findBottomLeftValue(self, root):
        if root is None:
            return 0
        queue = collections.deque()
        queue.append(root)
        result = 0
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                if i == 0:
                    result = node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return result
    # def findBottomLeftValue_recursive(self, root: TreeNode) -> int:
    #     self.max_depth = float('-inf')
    #     self.result = None
    #     self.traversal(root, 0)
    #     return self.result
    # def traversal(self, node, depth):
    #     if not node.left and not node.right:
    #         if depth > self.max_depth:
    #             self.max_depth = depth
    #             self.result = node.val
    #         return
    #     if node.left:
    #         self.traversal(node.left, depth + 1)
    #     if node.right:
    #         self.traversal(node.right, depth + 1)

    def hasPathSum(self, root: TreeNode, sum: int) -> bool:
        if not root:
            return False
        if not root.left and not root.right and sum == root.val:
            return True
        return self.hasPathSum(root.left, sum - root.val) or self.hasPathSum(root.right, sum - root.val)

class Tree02:
    def invertTree(self, root: TreeNode) -> TreeNode:
        if not root:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        #root.left, root.right = root.right, root.left
        return root

    def lowestCommonAncestor(self, root, p, q):
        if root == q or root == p or root is None:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left is not None and right is not None:
            return root
        if left is None and right is not None:
            return right
        elif left is not None and right is None:
            return left
        else:
            return None