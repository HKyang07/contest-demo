import collections
import heapq
import queue
import bisect
import itertools
import math
import functools
from typing import List, Dict
#import requests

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

print(type(round(2.9)))
co = collections.Counter()
a = co[0]
print('@111@'.split('@'))