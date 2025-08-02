import collections
import heapq
import queue
import bisect
import math
import itertools
import functools
import sys
import re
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

class Solution10:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        s, m, n = 0, len(grid), len(grid[0])
        grid = [x + [0] for x in grid] + [[0] * n]  # <-- 1)

        for row in range(m):
            for col in range(n):
                if grid[row][col] == 1:
                    s += 4 - 2 * (grid[row + 1][col] + grid[row][col + 1])  # <-- 2)
        return s

    def canIWin(self, maxChoosableInteger, desiredTotal):
        #https://leetcode.com/problems/can-i-win/solutions/159797/python-98-5-simple-readable-code-with-good-comments/
        seen = {}
        def can_win(choices, remainder):
            # if the largest choice exceeds the remainder, then we can win!
            if choices[-1] >= remainder:
                return True
            # if we have seen this exact scenario play out, then we know the outcome
            seen_key = tuple(choices)
            if seen_key in seen:
                return seen[seen_key]
            # we haven't won yet.. it's the next player's turn.
            for index in range(len(choices)):
                if not can_win(choices[:index] + choices[index + 1:], remainder - choices[index]):
                    seen[seen_key] = True
                    return True
            # uh-oh if we got here then next player won all permutations, we can't force their hand
            # actually, they were able to force our hand :(
            seen[seen_key] = False
            return False
        # let's do some quick checks before we journey through the tree of permutations
        summed_choices = (maxChoosableInteger + 1) * maxChoosableInteger / 2
        # if all the choices added up are less than the total, no-one can win
        if summed_choices < desiredTotal:
            return False
        # if the sum matches desiredTotal exactly then you win if there's an odd number of turns
        if summed_choices == desiredTotal:
            return maxChoosableInteger % 2
        # slow: time to go through the tree of permutations
        choices = list(range(1, maxChoosableInteger + 1))
        return can_win(choices, desiredTotal)

a = "I have an apple"
print(list(reversed(a)))
print(" ".join(a.split()[::-1]))
