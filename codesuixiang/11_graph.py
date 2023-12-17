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

class graph_prac:
    def __init__(self, n):
        self.father = list(range(n))
    def find(self, u):
        if self.father[u] == u:
            return u
        self.father[u] = self.find(self.father[u])
        return self.father[u]
    def union(self, u, v):
        self.father[self.find(u)] = self.find(v)