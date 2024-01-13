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

class DP_prac:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0]*(amount + 1)
        dp[0] = 1
        # 遍历物品
        for i in range(len(coins)):
            # 遍历背包
            for j in range(coins[i], amount + 1):
                dp[j] += dp[j - coins[i]]
        return dp[amount]
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)  # 创建动态规划数组，初始值为正无穷大
        dp[0] = 0  # 初始化背包容量为0时的最小硬币数量为0
        for coin in coins:  # 遍历硬币列表，相当于遍历物品
            for i in range(coin, amount + 1):  # 遍历背包容量
                #if dp[i - coin] != float('inf'):  # 如果dp[i - coin]不是初始值，则进行状态转移
                dp[i] = min(dp[i - coin] + 1, dp[i])  # 更新最小硬币数量
        if dp[amount] == float('inf'):  # 如果最终背包容量的最小硬币数量仍为正无穷大，表示无解
            return -1
        return dp[amount]  # 返回背包容量为amount时的最小硬币数量
    # https://leetcode.cn/problems/partition-equal-subset-sum/
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        target = sum(nums)
        if target&1 or n <= 1:
            return False
        target >>= 1
        dp = [False]*(target+1)
        dp[0] = True
        for i in range(0, n):
            for j in range(target, nums[i]-1, -1):
                dp[j] = dp[j] or dp[j-nums[i]]
        return dp[-1]

print(DP_prac().canPartition([1,5,10,6]))
q = [1,2,3]