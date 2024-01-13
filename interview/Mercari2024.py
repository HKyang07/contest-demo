import collections
import heapq
import queue
import bisect
import math
import itertools
import functools
import sys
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

def countSimilarPairs(words):
    sets = []
    for w in words:
        charset = set(w)
        flag = False
        for g in sets:
            if g[0] == charset:
                flag = True
                g[1] += 1
        if not flag:
            sets.append([charset, 1])
    return sum(math.comb(x[1], 2) for x in sets)

def countNumbers(arr):
    accu = [0]*(10**6+1)
    for i in range(1, 10**6+1):
        st = str(i)
        accu[i] += accu[i-1]
        if len(set(st)) == len(st):
            accu[i] += 1
    for n, m in arr:
        print(accu[m]-accu[n-1])

def getPopularityOrder(song_preferences):
    n, m = len(song_preferences), len(song_preferences[0])
    songs = [[0] * m for _ in range(m)]
    for pref in song_preferences:
        for i in range(m):
            for j in range(i+1, m):
                songs[pref[i]][pref[j]] += 1
    songpop = [0]*m
    for i in range(m):
        for j in range(m):
            if songs[i][j] > n//2 or songs[i][j] == n//2 and n % 2 == 0 and i < j:
                songpop[i] += 1
    return [x[0] for x in sorted(enumerate(songpop), key=lambda a: -a[1])]

print(set([1,2,3]) in [{0,1,3}, set([3,3,2,2,1])])
print(list(enumerate('adsgawreg')))