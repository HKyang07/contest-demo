import collections
import heapq
import queue
import bisect
import itertools
import math
import functools
from typing import List,Set,Dict

class Google2024Final:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)
        while l < r:
            mid = (l+r) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r = mid
            else:
                l = mid + 1
        return l
    def mySqrt(self, x: int) -> int:
        l, r = 0, x
        while l < r:
            mid = (l+r+1)//2
            if mid ** 2 == x:
                return mid
            elif mid ** 2 < x:
                l = mid
            else:
                r = mid - 1
        return l
    #https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if not nums:
            return [-1, -1]
        n = len(nums)
        l, r = 0, n-1
        while l < r:
            mid = (l+r) // 2
            if nums[mid] >= target:
                r = mid
            else:
                l = mid + 1
        if l == 0 and nums[l] != nums[0] or r == n-1 and nums[r] != nums[-1] or nums[l] != target:
            return [-1, -1]
        lb = l
        l, r = 0, n-1
        while l < r:
            mid = (l+r+1) // 2
            if nums[mid] <= target:
                l = mid
            else:
                r = mid - 1
        rb = l
        return [lb, rb]
    a = []
    def addA(self):
        global a
        Google2024Final.a = [10,20,30]
        Google2024Final.a.append(10)
        print(Google2024Final.a)
Google2024Final().addA()
print(Google2024Final.a)