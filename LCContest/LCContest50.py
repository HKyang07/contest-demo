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

class Solution50:
    # 要判断palin剩下所有的，不能只看一位
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s)-1
        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                return s[l:r] == s[l:r][::-1] or s[l+1:r+1] == s[l+1:r+1][::-1]
        return True

    def checkValidString(self, s):
        cmin = cmax = 0 # open parentheses count in range [cmin, cmax]
        for i in s:
            if i == '(':
                cmax += 1
                cmin += 1
            if i == ')':
                cmax -= 1
                cmin -= 1
            if i == '*':
                cmax += 1
                cmin -= 1
                # if `*` become `(` then openCount++
                # cmin--; if ` * ` become `)` then openCount--
                # if `*` become `` then nothing happens
                # So openCount will be in new range[cmin - 1, cmax + 1]
            if cmax < 0:
                return False
            if cmin < 0: # It's invalid if open parentheses count < 0 that's why cmin can't be negative
                cmin = 0
        return cmin == 0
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
class Solution51:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # d = DSU(1001)
        root = list(range(1001))
        def find(x):
            if root[x] == x:
                return x
            else:
                root[x] = find(root[x])
                return root[x]
        def check(x, y):
            return find(x) == find(y)
        def union(x, y):
            root[find(x)] = find(y)
        for e in edges:
            if check(e[0], e[1]):
                return e
            else:
                union(e[0], e[1])
class Solution52:
    #https://leetcode.com/problems/repeated-string-match/description/
    def repeatedStringMatch(self, a: str, b: str) -> int:
        k = len(b)//len(a)+1
        if not len(b)%len(a):
            k -= 1
        for ki in [k, k+1]:
            if b in a*ki:
                return ki
        return -1
    def longestUnivaluePath(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        self.res = 0
        self.search(root, root.val)
        return self.res
    # helper
    def search(self, root:TreeNode, target_value):
        if not root:
            return 0
        l, r = self.search(root.left, root.val), self.search(root.right, root.val)
        self.res = max(self.res, l + r)
        return max(l+1, r+1) if root.val == target_value else 0
    @functools.cache
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:
        if k == 0:
            return 1.0
        prob = 0
        for di in [(1,2),(2,1),(-1,2),(2,-1),(1,-2),(-2,1),(-1,-2),(-2,-1)]:
            r, c = row+di[0], column+di[1]
            if -1 < r < n and -1 < c < n:
                prob += 1/8*self.knightProbability(n, k-1, r, c)
        return prob
    #https://leetcode.com/contest/leetcode-weekly-contest-52/problems/maximum-sum-of-3-non-overlapping-subarrays/
    def maxSumOfThreeSubarrays(self, nums: List[int], k: int) -> List[int]:
        house = []
        n = len(nums)
        i = 0
        curr = 0
        for j in range(n):
            curr += nums[j]
            if j >= k-1:
                house.append(curr)
                curr -= nums[i]
                i += 1
        n = len(house)
        dp = [[[0, 0], [0, 0, 0], [0, 0, 0, 0]] for _ in range(n)]
        dp[0][0] = [house[0], 0]
        res = [0, 0, 0, 0]
        for i in range(1, n):
            dp[i][0] = max(dp[i-1][0], [house[i], -i])
            if i >= k:
                dp[i][1] = max(dp[i-1][1], [dp[i-k][0][0]+house[i], dp[i-k][0][1], -i])
                dp[i][2] = max(dp[i-1][2], [dp[i-k][1][0]+house[i], dp[i-k][1][1], dp[i-k][1][2], -i])
                res = max(res, dp[i][2])
        return [-x for x in res[1:]]
class Solution53:
    def hasAlternatingBits(self, n: int) -> bool:
        r = n % 2
        n >>= 1
        while n:
            if n % 2 == r:
                return False
            r = n % 2
            n >>= 1
        return True
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        self.curr = 0
        m, n = len(grid), len(grid[0])
        def search(x, y):
            for nx, ny in ((x+1,y),(x,y+1),(x-1,y),(x,y-1)):
                if -1<nx<m and -1<ny<n:
                    if grid[nx][ny]:
                        self.curr += 1
                        grid[nx][ny] = 0
                        search(nx, ny)
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    self.curr = 1
                    grid[i][j] = 0
                    search(i, j)
                    res = max(res, self.curr)
        return res
    #https://leetcode.com/problems/stickers-to-spell-word/
    def minStickers(self, stickers: List[str], target: str) -> int:
        stcoli = [collections.Counter(st) for st in stickers if set(st) & set(target)]
        dp = collections.Counter()
        dp[''] = 0
        def dfs(target):
            if target in dp:
                return dp[target]
            tarco = collections.Counter(target)
            minnum = float('inf')
            for stco in stcoli:
                if stco[target[0]] == 0:
                    continue
                newkey = ''.join(c*v for c, v in (tarco-stco).items()) # Counter is super NB, no <=0, same with set operator
                num = dfs(newkey)
                if num != -1:
                    minnum = min(minnum, num)
            dp[target] = minnum + 1 if minnum != float('inf') else -1
            return dp[target]
        dfs(target)
        return dp[target]
class Solution54:
    def findShortestSubArray(self, nums: List[int]) -> int:
        start = {}
        co = collections.Counter()
        maxcnt, minlen = 0, 10**5
        for i, a in enumerate(nums):
            if a not in start:
                start[a] = i
            co[a] += 1
            if co[a] > maxcnt:
                maxcnt, minlen = co[a], i - start[a] + 1
            elif co[a] == maxcnt and i - start[a] + 1 < minlen:
                minlen = i - start[a] + 1
        return minlen
    def countBinarySubstrings(self, s: str) -> int:
        if len(s) < 2:
            return 0
        prev, curr = 0, 1
        res = 0
        for i in range(1, len(s)):
            if s[i] == s[i-1]:
                curr += 1
            else:
                break
        k = i
        for i in range(k, len(s)):
            if s[i] == s[i-1]:
                curr += 1
            else:
                res += min(prev, curr)
                prev, curr = curr, 1
        res += min(prev, curr)
        return res
    # https://leetcode.com/problems/partition-to-k-equal-sum-subsets/solutions/108741/solution-with-reference/
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        su = sum(nums)
        n = len(nums)
        if su % k:
            return False
        bucket = [su // k] * k
        def dfs(pos):
            if pos == n:
                return True
            tried = set()
            for i in range(k):
                if bucket[i] not in tried and bucket[i] >= nums[pos]:
                    tried.add(bucket[i])
                    bucket[i] -= nums[pos]
                    if dfs(pos+1):
                        return True
                    bucket[i] += nums[pos]
            return False
        return dfs(0)
    #https://leetcode.com/problems/falling-squares/solutions/108764/easy-and-concise-python-solution-97/
    def fallingSquares(self, positions: List[List[int]]) -> List[int]:
        height = [0]
        pos = [0]
        res = []
        max_h = 0
        for left, side in positions:
            i = bisect.bisect_right(pos, left)
            j = bisect.bisect_left(pos, left + side)
            high = max(height[i - 1:j] or [0]) + side
            pos[i:j] = [left, left + side]
            height[i:j] = [high, height[j - 1]]
            max_h = max(max_h, high)
            res.append(max_h)
        return res
from bisect import bisect_left as bl, bisect_right as br
class Solution55:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        n = len(prices)
        dp = [[0, 0] for _ in range(n)]
        dp[0] = [-prices[0], 0]
        for i in range(1, n):
            dp[i][0] = max(dp[i-1][0], dp[i-1][1]-prices[i])
            dp[i][1] = max(dp[i-1][1], dp[i-1][0]+prices[i]-fee)
        return dp[-1][1]
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        l1, l2 = len(s1), len(s2)
        dp = [[0] * (l2 + 1) for _ in range(l1 + 1)]
        for i in range(l1):
            for j in range(l2):
                if s1[i] == s2[j]:
                    dp[i + 1][j + 1] = dp[i][j] + ord(s1[i])
                else:
                    dp[i + 1][j + 1] = max(dp[i][j + 1], dp[i + 1][j])
        result = sum(map(ord, s1 + s2)) - dp[l1][l2] * 2
        return result
#https://leetcode.com/contest/leetcode-weekly-contest-55/problems/range-module/
class RangeModule:
    def __init__(self):
        self.track = []
    def addRange(self, left, right):
        i, j = bl(self.track, left), br(self.track, right)
        self.track[i:j] = [left] * (i % 2 == 0) + [right] * (j % 2 == 0)
        # subtrack = []
        # if start % 2 == 0:
        #     subtrack.append(left)
        # if end % 2 == 0:
        #     subtrack.append(right)
        # self.track[start:end] = subtrack
    def removeRange(self, left, right):
        i, j = bisect.bisect_left(self.track, left), bisect.bisect_right(self.track, right)
        self.track[i:j] = [left] * (i % 2 == 1) + [right] * (j % 2 == 1)
    def queryRange(self, left, right):
        i, j = bisect.bisect_right(self.track, left), bisect.bisect_left(self.track, right)
        return i == j and i%2 == 1

class Solution56:
    def isOneBitCharacter(self, bits: List[int]) -> bool:
        n = len(bits)
        i = 0
        while i < n:
            if bits[i] == 0:
                i += 1
            else:
                i += 2
                if i >= n:
                    return False
        return True
    def compress(self, chars: List[str]) -> int:
        i = 0
        while i < len(chars):
            j = i + 1
            while j < len(chars) and chars[j] == chars[i]:
                j += 1
            if j > i + 1:
                k = str(j - i)
                chars[i:j] = [chars[i]] + list(k)
                i += len(k)
            i += 1
        return len(chars)
    def findLength(self, nums1: List[int], nums2: List[int]) -> int:
        n1, n2 = len(nums1), len(nums2)
        dp = [[0] * (n2 + 1) for _ in range(n1 + 1)]
        res = 0
        for i in range(1, n1 + 1):
            for j in range(1, n2 + 1):
                if nums1[i - 1] == nums2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                    res = max(res, dp[i][j])
        return res
    def smallestDistancePair(self, nums: List[int], k: int) -> int:
        def enough(distance) -> bool:  # two pointers
            count, i, j = 0, 0, 0
            while i < n or j < n:
                while j < n and nums[j] - nums[i] <= distance:
                    j += 1
                count += j - i - 1
                i += 1
            return count >= k

        nums.sort()
        n = len(nums)
        left, right = 0, nums[-1] - nums[0]
        while left < right:
            mid = left + (right - left) // 2
            if enough(mid):
                right = mid
            else:
                left = mid + 1
        return left
        # co = collections.Counter(nums)
        # hp = []
        # n = len(co)
        # keys = list(co.keys())
        # cnt = 0
        # for i in range(n-1):
        #     if co[keys[i]] > 1:
        #         x = math.comb(co[keys[i]], 2)
        #         heapq.heappush(hp, (0, x))
        #         cnt += x
        #         while cnt - hp[0][1] >= k:
        #             cnt -= hp[0][1]
        #             heapq.heappop(hp)
        #     for j in range(i+1, n):
        #         x = co[keys[i]]*co[keys[j]]
        #         heapq.heappush(hp, (-abs(keys[i]-keys[j]), x))
        #         cnt += x
        #         while cnt - hp[0][1] >= k:
        #             cnt -= hp[0][1]
        #             heapq.heappop(hp)
        # return -hp[0][0] if hp else 0
class Solution57:
    def longestWord(self, words: List[str]) -> str:
        valid = {""}
        words.sort(key=len)
        for w in words:
            if w[:-1] in valid:
                valid.add(w)
        return max(sorted(valid), key=len)
    #https://leetcode.com/problems/accounts-merge/description/
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent = {}
        email_to_name = {}
        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
        def union(i, j):
            parent[find(i)] = find(j)
        for account in accounts:
            name = account[0]
            for email in account[1:]:
                if email not in parent:
                    parent[email] = email
                email_to_name[email] = name
                union(email, account[1])  # account[1]: the first email
        trees = collections.defaultdict(list)
        for email in parent.keys():
            trees[find(email)].append(email)
        return [[email_to_name[root]] + sorted(emails) for (root, emails) in trees.items()]

    # https://leetcode.com/problems/remove-comments/
    # def removeComments(self, source: List[str]) -> List[str]:
    #     return filter(None, re.sub('//.*|/\*(.|\n)*?\*/', '', '\n'.join(source)).split('\n'))
    # //.*     # matches single line comments
    # |        # 'or' operator
    # /\*      # matches '/*',
    # (.|\n)*? # matches everything(including '\n') inside block comment
    #          # question mark will make regex '(.|\n)*' non-greedy or lazy
    # \*/      # matches '*/'
    # re.sub('//.*|/\*(.|\n)*?\*/', '', inputString) # replace matched result in the inputString with empty string.
class Solution58:
    # def Minimum Window Subsequence https://www.acwing.com/solution/LeetCode/content/212/
    # 给定两个串S和T，在S中找一个最小子串W，满足T是W的子序列。如果有个最小子串W满足要求，则返回最左边的那个。
    # 提醒了dp里面分别是子串和子序列的情况，一个连续一个不连续，dp里面就是可继承不可继承
        # 建立一个二维dp数组，大小为 | S | * | T |。
        # dp[i][j]表示S的(0~i)子串和T的(0~j)所对应最小W的长度
        # 对S和T中的每个位置进行匹配：
        # 1.如果S[i] != T[j]，则dp[i][j] = dp[i - 1][j] + 1。
        # 2.如果S[i] == T[j], 则dp[i][j] = min(dp[i - 1][j] + 1, dp[i - 1][j - 1] + 1)
        # 最后遍历dp[i][len(T)]，求出第一个最小的值ans和ans对应的i，S中从i - ans到i的的子串即为所求
        # 时间复杂度分析：对S和T中的每个位置进行计算，时间复杂度O( | S |∗ | T |)
    pass
class Solution59:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        res = []
        for x in range(left, right+1):
            flag = True
            for d in [int(c) for c in str(x)]:
                if d == 0 or x % d:
                    flag = False
                    break
            if flag:
                res.append(x)
        return res
    def countPalindromicSubsequences(self, s: str) -> int:
        pass
class MyCalendar:
    def __init__(self):
        self.sche = []
    def book(self, start: int, end: int) -> bool:
        # i = bisect.bisect(self.sche, start)
        # if i == len(self.sche):
        #     self.sche += [start, end]
        #     return True
        # if i & 1 == 0 and end <= self.sche[i]:
        #     self.sche[i:i] = [start, end]
        #     return True
        # return False
        # class MyCalendarTwo: triple booking
        bisect.insort(self.sche, (start, 1))
        bisect.insort(self.sche, (end, -1))
        booked = 0
        for time, n in self.sche:
            booked += n
            if booked == 3:
                self.sche.pop(bisect.bisect_left(self.sche, (start, 1))) # 理解！找index需要的是left
                self.sche.pop(bisect.bisect_left(self.sche, (end, -1)))
                return False
        return True
class Solution60:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        q = collections.deque([(sr, sc)])
        basecolor = image[sr][sc]
        if basecolor == color:
            return image
        image[sr][sc] = color
        m, n = len(image), len(image[0])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                nx, ny = x+dx, y+dy
                if -1 < nx < m and -1 < ny < n and image[nx][ny] == basecolor and image[nx][ny] != color:
                    q.append((nx, ny))
                    image[nx][ny] = color
        return image
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stk = []
        for a in asteroids:
            flag = True
            while stk:
                if a > 0 or stk[-1]*a > 0:
                    break
                else:
                    if abs(stk[-1]) > abs(a):
                        flag = False
                        break
                    elif abs(stk[-1]) == abs(a):
                        flag = False
                        stk.pop()
                        break
                    else:
                        stk.pop()
            if flag:
                stk.append(a)
        return stk
class Solution61:
    #https://leetcode.com/contest/weekly-contest-61/problems/daily-temperatures/
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stk = []
        res = [0]*n
        for i in range(n):
            while stk and temperatures[stk[-1]] < temperatures[i]:
                x = stk.pop()
                res[x] = i - x
            stk.append(i)
        return res
    def monotoneIncreasingDigits(self, n: int) -> int:
        if n < 10:
            return n
        di = [int(c) for c in str(n)]
        ln = len(di)
        i, j = 0, 1
        for j in range(1, ln):
            if di[j] < di[j-1]:
                di[i] -= 1
                di = di[:i+1]+[9]*(ln-i-1)
                break
            elif di[j] != di[j-1]:
                i = j
        return int(''.join([str(x) for x in di]))
    def deleteAndEarn(self, nums: List[int]) -> int:
        #https://leetcode.com/contest/weekly-contest-61/problems/delete-and-earn/
        points, prev, curr = [0] * 10001, 0, 0
        for num in nums:
            points[num] += num
        points[1] = max(points[0], points[1])
        for i in range(2, 10001):
            points[i] = max(points[i-1], points[i-2]+points[i])
            #prev, curr = curr, max(prev + value, curr)
        return points[-1]

    def cherryPickup(self, grid: List[List[int]]) -> int:
        # https://leetcode.com/contest/weekly-contest-61/problems/cherry-pickup/
        # https://leetcode.com/problems/cherry-pickup/solutions/380478/screw-dp-here-is-dfs-with-memorization-python/
        # copy
        N = len(grid)
        lookup = {}
        @functools.cache
        def solve(x1, y1, x2, y2):
            # check if we reached bottom right corner
            if x1 == N - 1 and y1 == N - 1:
                return grid[x1][y1] if grid[x1][y1] != -1 else float("-inf")
            # out of the grid and thorn check
            if x1 == N or y1 == N or x2 == N or y2 == N or grid[x1][y1] == -1 or grid[x2][y2] == -1:
                return float("-inf")
            # memorization check
            lookup_key = (x1, y1, x2, y2)
            if lookup_key in lookup:
                return lookup[lookup_key]
            # pick your cherries
            if x1 == x2 and y1 == y2:
                cherries = grid[x1][y1]
            else:
                cherries = grid[x1][y1] + grid[x2][y2]
            res = cherries + max(
                solve(x1 + 1, y1, x2 + 1, y2),  # right, right
                solve(x1, y1 + 1, x2, y2 + 1),  # down, down
                solve(x1 + 1, y1, x2, y2 + 1),  # right, down
                solve(x1, y1 + 1, x2 + 1, y2),  # down, right
            )
            lookup[lookup_key] = res
            return res

        res = solve(0, 0, 0, 0)
        return res if res > 0 else 0
class Solution62_by_app_academy:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #https://leetcode.com/contest/weekly-contest-by-app-academy/problems/network-delay-time/
        #https://leetcode.com/problems/network-delay-time/solutions/187713/python-concise-queue-heap-solutions/
        edge = collections.defaultdict(dict)
        for e in times:
            edge[e[0]][e[1]] = e[2]
        dis = [float('inf')]*(n+1)
        dis[k] = 0
        q = collections.deque([k])
        while q:
            u = q.popleft()
            for v in edge[u]:
                if dis[u] + edge[u][v] < dis[v]:
                    dis[v] = dis[u]+edge[u][v]
                    q.append(v)
        res = max(dis[1:])
        return res if res < float('inf') else -1
class Solution63:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [0]*(n+1)
        for i in range(2, n+1):
            dp[i] = min(dp[i-2]+cost[i-2], dp[i-1]+cost[i-1])
        return dp[-1]
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
        lic = collections.Counter()
        for c in licensePlate:
            if c.isalpha():
                lic[c.lower()] += 1
        def check(st: str):
            co = collections.Counter(st)
            for k in lic:
                if co[k] < lic[k]:
                    return False
            return True
        res = ''
        minlen = float('inf')
        for w in words:
            if check(w) and len(w) < minlen:
                res, minlen = w, len(w)
        return res
class Solution64:
    def dominantIndex(self, nums: List[int]) -> int:
        big = heapq.nlargest(2, [(x, i) for i, x in list(enumerate(nums))])
        return big[0][1] if big[0][0] >= big[1][0]*2 else -1
class Solution65:
    def reachNumber(self, target: int) -> int:
        #https://leetcode.com/problems/reach-a-number/solutions/112968/short-java-solution-with-explanation/
        target = abs(target)
        su = 0
        i = 0
        while su < target:
            i += 1
            su += i
        while (su-target)%2 == 1:
            i += 1
            su += i
        return i
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        # https://leetcode.com/problems/pyramid-transition-matrix/solutions/142509/my-python-dfs-solution/
        if len(bottom) <= 1:
            return False
        blockDict = {}
        for block in allowed:
            if block[:2] not in blockDict:
                blockDict[block[:2]] = []
            blockDict[block[:2]].append(block[2])
        def dfs(bottomLayer, nextLayer):
            if len(bottomLayer) == 1:
                return True
            if bottomLayer[:2] in blockDict:
                for nextElement in blockDict[bottomLayer[:2]]:
                    if len(bottomLayer) <= 2:
                        # move to next layer
                        if dfs(nextLayer + nextElement, ""):
                            return True
                    else:
                        if len(nextLayer) <= 0 or (nextLayer[-1] + nextElement) in blockDict:
                            if dfs(bottomLayer[1:], nextLayer + nextElement):
                                return True
            return False
        itertools.product()
        return dfs(bottom, "")
    def intersectionSizeTwo(self, intervals: List[List[int]]) -> int:
        #https://leetcode.com/problems/set-intersection-size-at-least-two/solutions/439986/python-keep-track-of-the-right-most-2-points/
        #先考虑苛刻的，再考虑包容强的
        intervals.sort(key=lambda x:(x[1], -x[0]))
        res = 0
        cur = []
        for start, end in intervals:
            if not cur or start > cur[1]:
                res += 2
                cur = [end-1, end]
            elif start > cur[0]:
                res += 1
                cur = [cur[1], end]
        return res
        # intervals = sorted((x, y) for x, y in intervals)
        # he = [(y, x) for x, y in intervals]
        # heapq.heapify(he)
        # co = collections.Counter()
        # res = set()
        # def checkNum(interval, nums):
        #     if co[interval] > 1:
        #         return co[interval]
        #     co[interval] = 0
        #     for x in nums:
        #         if interval[0] <= x <= interval[1]:
        #             co[interval] += 1
        #             if co[interval] > 1:
        #                 break
        #     return co[interval]
        # for itv in intervals:
        #     if co[itv] > 1:
        #         continue
        #     checkNum(itv, res)
        #     while he and checkNum((he[0][1], he[0][0]), res) > 1:
        #         heapq.heappop(he)
        #     if not he:
        #         break
        #     if co[itv] == 0:
        #         if he[0][0] <= itv[1]:
        #             res.add(he[0][0])
        #             res.add(he[0][0]-1)
        #         else:
        #             res.add(itv[1])
        #             res.add(itv[1] - 1)
        #     elif co[itv] == 1:
        #         if he[0][0] <= itv[1]:
        #             if he[0][0] not in res:
        #                 res.add(he[0][0])
        #             else:
        #                 res.add(he[0][0]-1)
        #         else:
        #             if itv[1] not in res:
        #                 res.add(itv[1])
        #             else:
        #                 res.add(itv[1] - 1)
        # return len(res)
class Solution66:
    pass
    # so many vip exclusive
class Solution67:
    def countPrimeSetBits(self, left: int, right: int) -> int:
        prime = [True]*101
        np = len(prime)
        prime[0] = prime[1] = False
        for x in range(2, int(math.sqrt(np))+1):
            if prime[x]:
                for y in range(x, np//x+1):
                    prime[x*y] = False
        res = 0
        for x in range(left, right+1):
            res += prime[bin(x).count('1')]
        return res
    def partitionLabels(self, s: str) -> List[int]:
        last = {}
        res = []
        for i, c in enumerate(s):
            last[c] = i
        be, en = 0, last[s[0]]
        for i in range(len(s)):
            if i == en:
                res.append(en-be+1)
                if i < len(s)-1:
                    be, en = i+1, last[s[i+1]]
            else:
                en = max(en, last[s[i]])
        return res
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:
        #https://leetcode.cn/problems/largest-plus-sign/solutions/1956480/zui-da-jia-hao-biao-zhi-by-leetcode-solu-jirt/
        pass #beautiful
class Solution68:
    #https://leetcode.com/problems/toeplitz-matrix/
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        # what if you can only load partial row at once?
        n = len(matrix[0])
        prev = [-1] * n
        for row in matrix:
            if prev[0] == -1:
                prev = row[:]
            elif prev[:-1] == row[1:]:
                prev = row[:]
            else:
                return False
            # for i in range(n-1, -1, -1):
            #     if i == 0 or prev[i] == -1:
            #         prev[i] = row[i]
            #     elif prev[i-1] == row[i]:
            #         prev[i] = row[i]
            #     elif prev[i-1] != row[i]:
            #         return False
        return True
    def reorganizeString(self, s: str) -> str:
        # https://leetcode.com/problems/reorganize-string/solutions/232469/java-no-sort-o-n-0ms-beat-100/
        # https://leetcode.cn/problems/reorganize-string/solutions/503439/javadai-ma-ji-bai-liao-100de-yong-hu-by-sdwwld/
        pass
class Solution69:
    #not done
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jset = set(jewels)
        res = 0
        for s in stones:
            if s in jset:
                res += 1
        return res
    def isIdealPermutation(self, nums: List[int]) -> bool:
        if len(nums) < 3:
            return True
        cap = nums[0]
        for i in range(2, len(nums)):
            if nums[i] < cap:
                return False
            cap = max(cap, nums[i-1])
        return True
class Solution70:
    def kthGrammar(self, n: int, k: int) -> int:
        root = 0
        for i in range(n-2, -1, -1):
            if k > 2**i:
                root = 1 - root
                k -= 2**i
                if k == 1:
                    return root
                elif k == 2:
                    return 1 - root
        if k == 1:
            return root
        elif k == 2:
            return 1 - root

class SolutionTry:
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

print(Solution69())
print(sorted(['abcd', 'abc']), 'ab'> 'a', sorted('cbadt'))
print('abcd'[::-1])
co = collections.Counter('zxxxcvbanm')
sco = collections.Counter('zxxcvbanmzkkk')
nco = sco - co
print(list(nco.items()))
a = [1, 2, 2, 2, 3, 4]
#print("here,", SolutionTry().myfunc())