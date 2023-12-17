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

class Greedy_prac:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        res = 0
        gi = 0
        for i in range(len(s)):  # 遍历饼干
            if gi < len(g) and g[gi] <= s[i]:  # 如果当前孩子的贪心因子小于等于当前饼干尺寸
                gi += 1  # 满足一个孩子，指向下一个孩子
        return gi  # 返回满足的孩子数目

    def maxSubArray(self, nums):
        result = float('-inf')  # 初始化结果为负无穷大
        count = 0
        for i in range(len(nums)):
            count += nums[i]
            if count > result:  # 取区间累计的最大值（相当于不断确定最大子序终止位置）
                result = count
            if count <= 0:  # 相当于重置最大子序起始位置，因为遇到负数一定是拉低总和
                count = 0
        return result
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key = lambda x: x[0])
        sl, sr = points[0][0], points[0][1]
        count = 1
        for p in points:
            if p[0] > sr:
                count += 1
                #sl = p[0]
                sr = p[1]
            else:
                #sl = max(sl, p[0])
                sr = min(sr, p[1])
        return count