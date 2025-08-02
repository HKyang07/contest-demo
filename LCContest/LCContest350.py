import collections
import heapq
import queue
import bisect
import itertools
import math
import functools
import sys
from typing import List, Dict, Optional
#import requests

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class LCContest351:
    def countBeautifulPairs(self, nums: List[int]) -> int:
        def gcd(a,b):
            if a < b:
                a, b = b, a
            while b:
                a, b = b, a%b
            return a
        n = len(nums)
        res = 0
        for i in range(n-1):
            for j in range(i+1,n):
                if gcd(int(str(nums[i])[0]), nums[j]%10) == 1:
                    res += 1
        return res
    def makeTheIntegerZero(self, num1: int, num2: int) -> int:
        #https://leetcode.com/problems/minimum-operations-to-make-the-integer-zero/
        x,y = num1, num2
        for k in range(1, 61):
            if (x - k * y).bit_count() <= k <= x - k * y:
                return k
        return -1
    def numberOfGoodSubarraySplits(self, nums: List[int]) -> int:
        prev = -1
        res = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                if not res:
                    res = 1
                if prev != -1:
                    res = res*(i-prev)%(10**9+7)
                prev = i
        return res
class LCContest352:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        res = 0
        n = len(nums)
        arr = [2 if x > threshold else 1 if x&1 else 0 for x in nums]
        l = -1
        i = 0
        for i in range(n):
            if arr[i] == 0 and l == -1:
                l = i
                res = max(res, 1)
            if i > 0:
                if arr[i] < 2 and arr[i] != arr[i-1] and l != -1:
                    res = max(res, i-l+1)
                else:
                    l = -1
                    if arr[i] == 0:
                        l = i
                        res = max(res, 1)
        return res
    def findPrimePairs(self, n: int) -> List[List[int]]:
        # Finding prime numbers using the Sieve of Eratosthenes algorithm
        prime = [True] * (n+1)
        prime[0] = prime[1] = False
        rt = int(math.sqrt(n))
        for i in range(2, rt+1):
            for j in range(i, n//i+1):
                prime[i*j] = False
        # rt = 2
        # while rt * rt <= n:
        #     if prime[rt]:
        #         for i in range(rt*rt, n+1, rt):
        #             prime[rt] = False
        #     rt += 1
        res = []
        for i in range(2, n//2+1):
            if prime[i] and prime[n-i]:
                res.append([i,n-i])
        return res
    def continuousSubarrays(self, nums: List[int]) -> int:
        #https://leetcode.com/contest/weekly-contest-352/problems/continuous-subarrays/
        n = len(nums)
        l = 0
        res = 0
        #https://leetcode.com/problems/continuous-subarrays/solutions/3706702/c-java-python-deque-clean-code/
        minq, maxq = collections.deque(), collections.deque()
        for r in range(n):
            while maxq and nums[maxq[-1]] < nums[r]: # monotonic essentials
                maxq.pop()
            maxq.append(r)
            while minq and nums[minq[-1]] > nums[r]:
                minq.pop()
            minq.append(r)
            while nums[maxq[0]] - nums[minq[0]] > 2:
                if minq[0] < maxq[0]:
                    l = minq[0] + 1
                    minq.popleft()
                else:
                    l = maxq[0] + 1
                    maxq.popleft()
            res += r-l+1
        return res
        #https://leetcode.com/problems/continuous-subarrays/solutions/3707414/python3-sliding-window-dictionary-simple-solution/
        # dic = {}
        # for r in range(n):
        #     dic2 = dic.copy()
        #     for val, idx in dic2.items():
        #         if abs(val-nums[r]) > 2:
        #             l = max(l, idx+1) # nb, elegant
        #             dic.pop(val)
        #     dic[nums[r]] = r
        #     res += r-l+1
        # return res
    def sumImbalanceNumbers(self, A: List[int]) -> int:
        #https://leetcode.com/problems/sum-of-imbalance-numbers-of-all-subarrays/solutions/3706561/java-c-python-two-loops-o-n/
        n = len(A)
        res = 0
        for i in range(n):
            s = set()
            cur = -1
            for j in range(i, n):
                cur += 0 if A[j] in s else 1 - (A[j] + 1 in s) - (A[j] - 1 in s)
                s.add(A[j])
                res += cur
        return res
class LCContest353:
    def maximumJumps(self, nums: List[int], target: int) -> int:
        n = len(nums)
        f = [0]*n
        for i in range(1, n):
            f[i] = max([f[j]+1 if abs(nums[j]-nums[i]) <= target and f[j] >= 0 else -1 for j in range(i)])
        return f[-1]
    def maxNonDecreasingLength(self, A: List[int], B: List[int]) -> int:
        n = len(A)
        f = [[1, 1] for _ in range(n)]
        res = 1
        for i in range(1, n):
            k = 0
            for num in (A[i], B[i]):
                if num >= A[i-1] and num >= B[i-1]:
                    f[i][k] = max(f[i-1])+1
                elif A[i-1] <= num <= B[i-1] or A[i-1] >= num >= B[i-1]:
                    if num >= A[i-1]:
                        f[i][k] = f[i-1][0]+1
                    else:
                        f[i][k] = f[i-1][1]+1
                k += 1
            res = max(res, max(f[i]))
        return res
    def checkArray(self, nums: List[int], k: int) -> bool:
        #https://leetcode.com/problems/apply-operations-to-make-all-array-elements-equal-to-zero/solutions/3739101/java-c-python-greedy-sliding-window/
        # cur = 0
        # for i, num in enumerate(nums):
        #     nums[i] -= cur
        #     if nums[i] < 0:
        #         return False
        #     cur += nums[i]
        #     if i >= k-1:
        #         cur -= nums[i-k+1]
        #         if cur < 0:
        #             return False
        # return cur == 0
        if k == 1:
            return True
        dic = collections.Counter()
        cur = 0
        if nums[0] > 0:
            dic[0] = nums[0]
            cur += nums[0]
        for i in range(1, len(nums)):
            if nums[i]-nums[i-1] > 0:
                dic[i] = nums[i]-nums[i-1]
                cur += dic[i]
            if dic[i - k + 1] > 0:
                cur -= dic[i - k + 1]
                nums[i] -= dic[i - k + 1]
                dic.pop(i - k + 1)
            if cur != nums[i]:
                return False
        return len(dic) == 0
class LCContest354:
    def sumOfSquares(self, nums: List[int]) -> int:
        res, n = 0, len(nums)
        for i in range(n):
            if n % (i+1) == 0:
                res += nums[i]**2
        return res
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        #https://leetcode.com/problems/maximum-beauty-of-an-array-after-applying-operation/solutions/3771308/java-c-python-sliding-window/
        nums.sort()
        n = len(nums)
        res = 1
        for i in range(n):
            res = max(res, bisect.bisect(nums, nums[i]+2*k)-i)
            if res >= n-i-1:
                break
        return res
    def minimumIndex(self, nums: List[int]) -> int:
        co = collections.Counter(nums)
        n = len(nums)
        d, dk = max(co.items(), key=lambda x: x[1])
        ld = 0
        for i in range(n):
            if nums[i] == d:
                ld += 1
            if ld*2 > i+1 and (dk-ld)*2 > n-i-1:
                return i
        return -1
    def longestValidSubstring(self, word: str, forbidden: List[str]) -> int:
        setF=set(forbidden)
        res=left=0
        for i in range (len(word)):
            for j in range (max(left,i-10),i+1):
                if word[j:i+1] in setF:
                    left=j+1
            res=max(res,i-left+1)
        return res
class LCContest355:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
        return [sp for st in words for sp in st.split(separator) if sp]
    def maxArrayValue(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0
        i = n-1
        while i >= 0:
            res = res + nums[i] if nums[i] <= res else nums[i]
            i -= 1
            # k = i-1
            # while k >= 0:
            #     if nums[k] <= nums[i]:
            #         nums[i] += nums[k]
            #         res = max(res, nums[i])
            #         nums[k] = 0
            #         k -= 1
            #     else:
            #         res = max(res, nums[k])
            #         break
            # i = k
        return res
class LCContest356:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        types = len(set(nums))
        n = len(nums)
        i = 0
        co = collections.Counter()
        res = 0
        for j in range(n):
            co[nums[j]] += 1
            while len(co) >= types:
                res += n-j
                co[nums[i]] -= 1
                if co[nums[i]] <= 0:
                    co.pop(nums[i])
                i += 1
        return res
    def merge(self, s1, s2):
        if s2 in s1:
            return s1
        for i in range(len(s1)):
            if s2.startswith(s1[i:]):
                return s1[:i] + s2
        return s1 + s2
    @functools.cache
    def minimumString(self, a: str, b: str, c: str) -> str:
        return sorted([
      self.merge(self.merge(a, b), c),
      self.merge(self.merge(b, a), c),
      self.merge(self.merge(c, b), a),
      self.merge(self.merge(b, c), a),
      self.merge(self.merge(a, c), b),
      self.merge(self.merge(c, a), b)], key=lambda x: (len(x), x))[0]
class LCContest357:
    def finalString(self, s: str) -> str:
        out = []
        for c in s:
            if c == 'i':
                out.reverse()
            else:
                out.append(c)
        return ''.join(out)
    def canSplitArray(self, nums: List[int], m: int) -> bool:
        n = len(nums)
        if n <= 2:
            return True
        for i in range(n-1):
            if nums[i] + nums[i+1] >= m:
                return True
        return False
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        A = []  # thieves
        m, n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    A.append([i, j])
        visited = [[0 for j in range(n)] for i in range(m)]
        distance = [[0 for j in range(n)] for i in range(m)]
        # find the minimum mahatten distance of each cell to theives
        depth = 0
        while A:
            B = []
            for i, j in A:
                if not visited[i][j]:
                    visited[i][j] = 1
                    distance[i][j] = depth
                    for x, y in [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]:
                        if 0 <= x < m and 0 <= y < n:
                            B.append([x, y])
            A = B
            depth += 1
        # start from 0,0 and use dijkstra
        visited = [[0 for j in range(n)] for i in range(m)]
        pq = [[-distance[0][0], 0, 0]]
        while pq:
            dis, i, j = heapq.heappop(pq)
            if visited[i][j]:
                continue
            visited[i][j] = 1
            if i == m - 1 and j == n - 1:
                return -dis
            for x, y in [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]:
                if 0 <= x < m and 0 <= y < n:
                    heapq.heappush(pq, [-min(-dis, distance[x][y]), x, y])
        return -1
class LCContest358:
    def maxSum(self, nums: List[int]) -> int:
        digit_max_num = collections.defaultdict(int)
        res = -1
        for x in nums:
            maxd = max(str(x))
            if maxd in digit_max_num:
                res = max(res, digit_max_num[maxd]+x)
            digit_max_num[maxd] = max(digit_max_num[maxd], x)
        return res
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        sys.set_int_max_str_digits(0)
        cur = head
        num = 0
        while cur:
            num = num*10+cur.val
            cur = cur.next
        dummy = cur = ListNode()
        for c in str(num*2):
            cur.next = ListNode(int(c), None)
            cur = cur.next
        return dummy.next
    def minAbsoluteDifference(self, nums: List[int], x: int) -> int:
        q = []
        res = float('inf')
        for i in range(x, len(nums)):
            bisect.insort(q, nums[i-x])
            k = bisect.bisect(q, nums[i])
            l = q[k-1] if k > 0 else float('-inf')
            r = q[k] if k < len(q) else float('inf')
            res = min(res, nums[i]-l, r-nums[i])
        return res
        # nums = sorted((val, idx) for idx, val in enumerate(nums))
        # st1, st2, res =[], [], float('inf')
        # for val, idx in nums:
        #     heapq.heappush(st1, (idx, val))
        #     heapq.heappush(st2, (-idx, val))
        #     while st1 and st1[0][0]+x <= idx:
        #         res = min(res, val-heapq.heappop(st1)[1])
        #     while st2 and -st2[0][0]-x >= idx:
        #         res = min(res, val-heapq.heappop(st2)[1])
        # return res

print(type(round(2.9)))
co = collections.Counter()
a = LCContest356().countCompleteSubarrays([1,2,3,4])
print(bisect.bisect([1,3,4,5,6],10))
print(float('inf')+float('inf'))