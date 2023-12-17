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

class Recursive_prac:
    def __init__(self):
        self.letterMap = [
            "",     # 0
            "",     # 1
            "abc",  # 2
            "def",  # 3
            "ghi",  # 4
            "jkl",  # 5
            "mno",  # 6
            "pqrs", # 7
            "tuv",  # 8
            "wxyz"  # 9
        ]
    def getCombinations(self, digits, idx, path, res):
        if idx >= len(digits):
            res.append(''.join(path))
            return
        st = self.letterMap[int(digits[idx])]
        for c in st:
            self.getCombinations(digits, idx+1, path+[c], res)
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        if len(digits) > 0:
            self.getCombinations(digits, 0, [], res)
        return res