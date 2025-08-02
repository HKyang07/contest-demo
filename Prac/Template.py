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

class TrieNode: # Trie template, interesting
    def __init__(self):
        self.child = collections.defaultdict(TrieNode)
        self.sum = 0  # Store the sum of values of all strings go through this node.
class MapSum:  # 24 ms, faster than 97.01%
    def __init__(self):
        self.trieRoot = TrieNode()
        self.map = collections.defaultdict(int)
    def insert(self, key: str, val: int) -> None:
        diff = val - self.map[key]
        curr = self.trieRoot
        for c in key:
            curr = curr.child[c]
            curr.sum += diff
        self.map[key] = val
    def sum(self, prefix: str) -> int:
        curr = self.trieRoot
        for c in prefix:
            if c not in curr.child:
                return 0
            curr = curr.child[c]
        return curr.sum
class DSU:
    def __init__(self, n):
        self.root = list(range(n))
    def find(self, x):
        if self.root[x] == x:
            return x
        else:
            self.root[x] = self.find(self.root[x])
            return self.root[x]
    def check(self, x, y):
        return self.find(x) == self.find(y)
    def union(self, x, y):
        self.root[self.find(x)] = self.find(y)

class Solution100:
    def myfunc(self):
        score = 100
        def infunc(x):
            a.append([1,2,3])
            # score += 1 error
            x = score
            print(x)
        a = []
        infunc(123)
        print(a)

#print(Solution62().networkDelayTime([[1,2,1],[2,3,2],[1,3,4]], 3, 1))
print(max('1234','123'))
co = collections.Counter('zxxxcvbanm')
sco = collections.Counter('zxxcvbanmzkkk')
nco = sco - co
print(list(nco.items()))
a = [1, 2, 2, 2, 3, 4]