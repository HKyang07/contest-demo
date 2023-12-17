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

class Solution231213:
    #704 https://leetcode.cn/problems/binary-search/
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1
        while l <= r:
            m = l + (r - l) // 2
            if nums[m] == target:
                return m
            elif nums[m] > target:
                r = m - 1
            else:
                l = m + 1
        return -1
        # if nums[l] == target:
        #     return l
        # else:
        #     return -1
    #27 https://leetcode.cn/problems/remove-element/description/
    def removeElement(self, nums: List[int], val: int) -> int:
        sp, fp = 0, 0
        for fp in range(len(nums)):
            if nums[fp] != val:
                nums[sp] = nums[fp]
                sp += 1
        return nums
    #977 https://leetcode.cn/problems/squares-of-a-sorted-array/
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l, r = 0, len(nums)-1
        res = []
        while l <= r:
            if nums[l]**2 > nums[r]**2:
                res.append(nums[l]**2)
                l += 1
            else:
                res.append(nums[r]**2)
                r -= 1
        if len(res) == len(nums):
            return res[::-1]
    # 209 https://leetcode.cn/problems/minimum-size-subarray-sum/
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        cur = 0
        res = len(nums) + 1
        for r in range(len(nums)):
            cur += nums[r]
            while cur >= target:
                res = min(res, r-l+1)
                cur -= nums[l]
                l += 1
        return res if res != len(nums) + 1 else 0
    #59 https://leetcode.cn/problems/spiral-matrix-ii/
    def generateMatrix(self, n: int) -> List[List[int]]:
        ma = [[0]*n for _ in range(n)]
        d = ((0, 1), (1, 0), (0, -1), (-1, 0))
        di = 0
        x, y = 0, 0
        for i in range(1, n**2+1):
            ma[x][y] = i
            tx, ty = x+d[di][0], y+d[di][1]
            if -1 < tx < n and -1 < ty < n and ma[tx][ty] == 0:
                x, y = tx, ty
            else:
                di = (di+1) % 4
                x, y = x+d[di][0], y+d[di][1]
        return ma
    #226 https://leetcode.cn/problems/invert-binary-tree/
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        l = self.invertTree(root.left)
        r = self.invertTree(root.right)
        root.left, root.right = r, l
        return root
    #203 https://leetcode.cn/problems/remove-linked-list-elements/
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        cur = dummy
        while cur.next:
            if cur.next.val == val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return dummy.next
    #206 https://leetcode.cn/problems/reverse-linked-list/
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #dummy = ListNode(next=head)
        pre, cur = None, head
        while cur:
            tmp = cur.next
            cur.next = pre
            pre, cur = cur, tmp
        return pre
    atest = []
    def mytest(self, a:int):
        self.atest.append(a)
        print(self.atest)
        print(Solution231213.atest)
