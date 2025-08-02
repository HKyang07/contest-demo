import collections
import heapq
import queue
import bisect
import itertools
import math
import functools
from typing import List, Dict
#import requests

class LeetcodeContest330:
    def distinctIntegers(self, n: int) -> int:
        if n < 3:
            return 1
        else:
            return n-1
    def monkeyMove(self, n: int) -> int:
        mod = 10**9 + 7                 #Fast Pow !!!!
        base = 2
        res = 1
        while n > 0:
            if n % 2:
                res = (res*base) % mod
            base = (base*base) % mod
            n >>= 1
        return (res-2+mod) % mod
        #return (pow(2, n, mod)-2) % mod
    def putMarbles(self, weights: List[int], k: int) -> int:
        p = sorted([weights[i] + weights[i + 1] for i in range(len(weights) - 1)]) # partition, each pair of adjacent number
        return sum(p[len(p) - k + 1:]) - sum(p[:k - 1])
    def countQuadruplets(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n  # store the PEAK j 算一次对比，剩下两次对比，On2搞定
        ans = 0
        for j in range(n):
            prev_small = 0
            for i in range(j):
                if nums[j] > nums[i]:
                    prev_small += 1
                    ans += dp[i]
                elif nums[j] < nums[i]:
                    dp[i] += prev_small
        return ans
class InterviewAround230525:
    def solution(self, S: str): # SmartNews P2 delete AB or CD
        # Implement your solution here
        n = len(S)
        if n < 2:
            return S
        st = 'X'+S+'X'
        n += 2
        next = list(range(1, n+1))
        prev = list(range(-1, n-1))
        se = {'AB', 'BA', 'CD', 'DC'}
        i = 1
        while i < n-2:
            if st[i]+st[next[i]] in se:
                next[prev[i]] = next[next[i]]
                prev[next[next[i]]] = prev[i]
                i = prev[i]
            else:
                i = next[i]
        res = ''
        i = 0
        while i < n:
            if st[i] != 'X':
                res += st[i]
            i = next[i]
        return res
class LeetcodeContest331:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        arr = [-x for x in gifts]
        heapq.heapify(arr)
        for i in range(k):
            heapq.heapreplace(arr, -int(math.sqrt(-arr[0])))
        return -sum(arr)
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        pre = [0 for _ in range(len(words))]
        vowel = {'a','i','u','e','o'}
        for i, st in enumerate(words):
            if i > 0:
                pre[i] = pre[i-1]
            if st[0] in vowel and st[-1] in vowel:
                pre[i] += 1
        ans = []
        for q in queries:
            if q[0] > 0:
                ans.append(pre[q[1]]-pre[q[0]-1])
            else:
                ans.append(pre[q[1]])
        return ans
    def minCapability(self, nums: List[int], k: int) -> int:
        n = len(nums)
        maxnum = 10**9+1
        f = [[0]*(k+1) for _ in range(n)]
        for i in range(n):
            for j in range(1,k+1):
                if j > (i+2)//2:
                    f[i][j] = maxnum
                elif i == 0:
                    f[i][j] = nums[i]
                elif i == 1:
                    f[i][j] = min(nums[i], nums[i-1])
                else:
                    f[i][j] = min(f[i-1][j], max(nums[i], f[i-2][j-1]))
        return f[n-1][k]
    def minCost(self, basket1: List[int], basket2: List[int]) -> int:
        pass
        # basket1.sort()
        # basket2.sort()
        # print(basket1)
        # print(basket2)
        # n = len(basket1)
        # b1, b2 = [], []
        # for i in range(n):
        #     if basket1[i] != basket2[i]:
        #         b1.append(basket1[i])
        #         b2.append(basket2[i])
        # print(b1)
        # print(b2)
        # b1.remove(84)
        # b2.remove(84)
        # co = collections.Counter(b1+b2)
        # print(co)
        # for x in set(co.values()):
        #     if x & 1:
        #         return -1
        # res = 0
        # l1 = []
        # l2 = []
        # b1co = collections.Counter(b1)
        # for x,v in sorted(co.items()):
        #     v = v//2
        #     if b1co[x] < v:
        #         l1 += [x]*(v-b1co[x])
        #     elif b1co[x] > v:
        #         l2 += [x]*(b1co[x]-v)
        # print(l1)
        # print(l2)
        # for x, y in zip(l1, l2[::-1]):
        #     res += min(x, y)
        # return res
class Rakuten230531:
    @staticmethod
    def solution(S):
        # Implement your solution here
        numst = [int(x) for x in S]
        su = sum(numst)
        res = 0
        for x in numst:
            other_sum = su - x
            for i in range(10):
                if (other_sum+i) % 3 == 0:
                    res += 1
        if int(S) % 3 == 0: # delete the duplicate count when S is divisible by 3
            res -= len(S)-1
        return res
    @staticmethod
    def solution230605(A:list[int]):
        # Implement your solution here
        n = len(A)
        f = [collections.defaultdict(int) for _ in range(n)]
        f[1][A[0]+A[1]] = 1
        res = 1
        for i in range(2, n):
            f[i] = f[i-1].copy()
            cur_sum = A[i]+A[i-1]
            if f[i-2][cur_sum]+1 > f[i][cur_sum]:
                f[i][cur_sum] = f[i-2][cur_sum]+1
            if f[i][cur_sum] > res:
                res = f[i][cur_sum]
        return res
class testMoneyForward:
    def mainMoneyForward01(self, lines:list[str]):
        # このコードは標準入力と標準出力を用いたサンプルコードです。
        # このコードは好きなように編集・削除してもらって構いません。
        # ---
        # This is a sample code to use stdin and stdout.
        # Edit and remove this code as you like.
        a, b, c, d = [int(x) for x in lines[0].split(' ')]
        res = 0
        for i, v in enumerate(lines[2:]):
            #print("line[{0}]: {1}".format(i, v))
            data = v.split(' ')
            time, dis = data[0], int(data[1])
            multi = 1
            if int(time[:2]) >= 22:
                multi = 1.2
            if dis <= a:
                res += b * multi
            else:
                base = b + (dis-a)//c*d
                if (dis-a)%c > 0:
                    base += d
                res += int(base * multi)
        print(res)
    def main04Screening(self, lines):
        # qa,qb = [], []
        # for v in lines[1:]:
        #     if v == '2':
        #         print(len(qa))
        #     else:
        #         t, a, b = [int(x) for x in v.split(' ')]
        #         i = bisect.bisect_left(qa, a)
        #         j = bisect.bisect_left(qb, b)
        #         ii = len(qb) - i
        #         jj = len(qa) - j
        #         if j == ii:
        #             qa.insert(i, a)
        #             qb.insert(j, b)
        #         elif j > ii:
        #             qa = qa[:jj]+qa[i:]
        #             qb = qb[:ii]+qb[j:]
        dic1, dic2 = {}, {}
        for v in lines[1:]:
            if v == '2':
                print(len(dic1))
            else:
                t, a, b = [int(x) for x in v.split(' ')]
                if a in dic1 or b in dic2:
                    a = max(a, dic2[b])
                    b = max(b, dic1[a])
                update = False
                delete = []
                for x, y in dic1.items():
                    if x > a and y > b:
                        break
                    if x < a and y < b:
                        update = True
                        delete.append((x,y))
                if update:
                    for x, y in delete:
                        dic1.pop(x)
                        dic2.pop(y)
                    dic1[a] = b
                    dic2[b] = a
class LeetcodeContest332:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        n = len(nums)
        i, j = 0, n - 1
        res = 0
        while i < j:
            res += int(str(nums[i])+str(nums[j]))
            i += 1
            j -= 1
        if i == j:
            res += nums[i]
        return res
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        nums.sort()
        def countLess(nums, t):
            i, j = 0, len(nums)-1
            count = 0
            while i < j:
                if nums[i] + nums[j] <= t:
                    count += j-i
                    i += 1
                else:
                    j -= 1
            return count
        return countLess(nums, upper) - countLess(nums, lower-1)
    def substringXorQueries(self, s: str, queries: List[List[int]]) -> List[List[int]]:
        res = []
        for q in queries:
            binum = bin(q[0]^q[1])[2:]
            i = s.find(binum)
            if i != -1:
                res.append([i, i+len(binum)-1])
            else:
                res.append([-1,-1])
        return res
class Amazon230711:
    # Complete the 'getkRepValue' function below.
    # The function is expected to return a LONG_INTEGER.
    # The function accepts following parameters:
    #  1. STRING user_history
    #  2. INTEGER k
    @staticmethod
    def getkRepValue(user_history, k):
        # Write your code here
        n = len(user_history)
        rec = [[0] * 26 for _ in range(n)]
        for i, c in enumerate(user_history):
            if i > 0:
                rec[i] = rec[i - 1][:]
            rec[i][ord(c) - ord('a')] += 1
        def isRepetitive(i, j):
            if i == 0:
                return max(rec[j]) >= k
            else:
                for x in range(26):
                    if rec[j][x] - rec[i - 1][x] >= k:
                        return True
                return False
        res = 0
        for i in range(n):
            # dic = collections.Counter()
            # for j in range(i,n):
            #     dic[user_history[j]]+=1
            #     if dic[user_history[j]] >= k:
            #         res += n-j
            #         break
            l, r = i, n - 1
            while l < r:
                mid = (l + r) // 2
                if isRepetitive(i, mid):
                    r = mid
                else:
                    l = mid + 1
            if isRepetitive(i, l):
                res += n - l
        return res
    # if __name__ == '__main__':
    #     fptr = open(os.environ['OUTPUT_PATH'], 'w')
    #     user_history = input()
    #     k = int(input().strip())
    #     result = getkRepValue(user_history, k)
    #     fptr.write(str(result) + '\n')
    #     fptr.close()
class LeetcodeContest333:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        # append and extend!! extend == +=, slice is a list!, dict set cannot be modified in loop but list can
        # due to unordered implementation before 3.6
        i, j = 0, 0
        res = []
        while i<len(nums1) and j<len(nums2):
            if nums1[i][0] == nums2[j][0]:
                res.append([nums1[i][0], nums1[i][1]+nums2[j][1]])
                i += 1
                j += 1
            else:
                res.append(nums1[i] if nums1[i][0] < nums2[j][0] else nums2[j])
                if nums1[i][0] < nums2[j][0]:
                    i += 1
                else:
                    j += 1
        if i < len(nums1):
            res += nums1[i:]
        else:
            res += nums2[j:]
        return res
    def minOperations(self, n: int) -> int:
        res = 0
        bilen = len(bin(n)[2:])
        i = -1
        while -i < bilen+2:
            bn = bin(n)
            if bn[i] == '0':
                pass
            elif bn[i-1] == '1':
                n += 2**(-i-1)
                res += 1
            elif bn[i-1] == '0':
                res += 1
            elif bn[i-1] == 'b':
                res += 1
                break
            i -= 1
        return res

class LeetcodeContest337:
    def evenOddBit(self, n: int) -> List[int]:
        bn = bin(n)[:1:-1]
        res = [0, 0]
        for i in range(len(bn)):
            if int(bn[i]):
                res[i & 1] += 1
        return res
    def checkValidGrid(self, grid: List[List[int]]) -> bool:
        n = len(grid)
        x, y = 0, 0
        if grid[x][y] != 0:
            return False
        for i in range(n*n):
            if i == n*n-1:
                return True
            flag = False
            for nx, ny in ((x+2,y+1),(x+2,y-1),(x-2,y+1),(x-2,y-1),(x+1,y+2),(x+1,y-2),(x-1,y+2),(x-1,y-2)):
                if -1<nx<n and -1<ny<n:
                    if grid[nx][ny] == i+1:
                        flag = True
                        x, y = nx, ny
                        break
            if not flag:
                return False
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        # difficult!!! 2**n subsets and each group house robber and consider duplicate numbers!
        def calcHouseRobber(n):
            f = [0] * (n+1)
            f[0], f[1] = 1, 2
            for i in range(2,n+1):
                f[i] = f[i-1] + f[i-2]
            return f[n]
        nums.sort()
    def findSmallestInteger(self, nums: List[int], value: int) -> int:
        rmd = [x % value for x in nums]
        co = collections.Counter(rmd)
        for i in range(10**5):
            re = i % value
            if re in co and co[re] > 0:
                co[re] -= 1
            else:
                return i
        return i + 1

class LeetcodeContest338:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        if k > numOnes + numZeros:
            return numOnes - k + numOnes + numZeros
        elif k > numOnes:
            return numOnes
        else:
            return k
    def primeSubOperation(self, nums: List[int]) -> bool:
        prime = [True] * 1001
        prime[0] = prime[1] = False
        for i in range(2, 501):
            if prime[i]:
                for j in range(2, 1000//i+1):
                    prime[i*j] = False
        for i in range(nums[0]-1, 1, -1):
            if prime[i]:
                nums[0] -= i
                break
        for i in range(1, len(nums)):
            for j in range(nums[i]-nums[i-1]-1, 1, -1):
                if prime[j]:
                    nums[i] -= j
                    break
            if nums[i] <= nums[i-1]:
                return False
        return True
    def minOperations(self, nums: List[int], queries: List[int]) -> List[int]:
    # https://leetcode.com/contest/weekly-contest-338/problems/minimum-operations-to-make-all-array-elements-equal/
        nums.sort()
        n = len(nums)
        accu = nums[:]
        for i in range(1, n):
            accu[i] += accu[i-1]
        res = []
        for q in queries:
            k = bisect.bisect(nums, q)
            if k == 0:
                res.append(accu[n-1] - q*n)
            elif k == n:
                res.append(q*n - accu[n-1])
            else:
                res.append(q*k-accu[k-1]+accu[n-1]-accu[k-1]-q*(n-k))
        return res
    def collectTheCoins(self, coins: List[int], edges: List[List[int]]) -> int:
        #!!https://leetcode.com/problems/collect-coins-in-a-tree
        E = collections.defaultdict(set)
        for a, b in edges:
            E[a].add(b)
            E[b].add(a)
        keep = [3] * len(coins)
        def trim(a):
            if len(E[a]) != 1 or coins[a] > 2:
                keep[a] = 3
                return
            keep[a] = coins[a]
            for b in E[a]:
                coins[b] = max(coins[b], coins[a] and coins[a] + 1)
                E[b].remove(a)
                trim(b)
        for a in [node for node, edge in E.items() if len(edge) == 1]:
            trim(a)
        res = sum([x > 2 for x in keep])
        return res and 2 * (res - 1)
class LeetcodeContest339:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        dic = {'0': 0, '1': 0}
        dic[s[0]] += 1
        res = 0
        for i in range(1, len(s)):
            if s[i] == '0':
                if s[i-1] == '1':
                    res = max(res, min(dic.values()))
                    dic['0'] = 1
                    dic['1'] = 0
                else:
                    dic[s[i]] += 1
            else:
                dic[s[i]] += 1
        res = max(res, min(dic.values()))
        return res*2
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        res = [set()]
        for x in nums:
            flag = False
            for se in res:
                if x not in se:
                    se.add(x)
                    flag = True
                    break
            if not flag:
                res.append({x})
        return [list(x) for x in res]
    def miceAndCheese(self, reward1: List[int], reward2: List[int], k: int) -> int:
        diff = []
        n = len(reward1)
        for i in range(n):
            diff.append((reward1[i]-reward2[i], i))
        diff.sort(reverse=True)
        res = 0
        for i in range(n):
            if i < k:
                res += reward1[diff[i][1]]
            else:
                res += reward2[diff[i][1]]
        return res
    def minReverseOperations(self, n: int, p: int, banned: List[int], k: int) -> List[int]:
        # https://leetcode.com/problems/minimum-reverse-operations/solutions/
        pass
class LeetcodeContest340:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        def is_prime(num):
            if num <= 1:
                return False
            for i in range(2, int(math.sqrt(num)) + 1):
                if num % i == 0:
                    return False
            return True
        largest_prime = 0
        n = len(nums)
        for i in range(n):
            if is_prime(nums[i][i]):
                largest_prime = max(largest_prime, nums[i][i])
            if is_prime(nums[i][n-i-1]):
                largest_prime = max(largest_prime, nums[i][n-i-1])
        return largest_prime

    def distance(self, nums: List[int]) -> List[int]:
        dic = collections.defaultdict(list)
        n = len(nums)
        arr = [0]*n
        for i in range(n):
            dic[nums[i]].append(i)
        for v in dic.values():
            if len(v) > 1:
                dis = sum([x-v[0] for x in v[1:]])
                arr[v[0]] = dis
                nv = len(v)
                for i in range(1, nv):
                    dis = dis + (i-nv+i) * (v[i]-v[i-1])
                    arr[v[i]] = dis
        return arr
    def minimizeMax(self, nums: List[int], p: int) -> int:
        # https://leetcode.com/problems/minimize-the-maximum-difference-of-pairs/solutions/3395750/java-c-python-binary-search/
        nums.sort()
        n = len(nums)
        def valid(x):
            i = 0
            cnt = 0
            while i < n-1:
                if nums[i+1]-nums[i] <= x:
                    cnt += 1
                    i += 2
                    if cnt >= p:
                        return True
                else:
                    i += 1
            return cnt >= p
        lo, hi = 0, nums[-1]-nums[0]
        while lo < hi:
            mid = (lo+hi)//2
            if valid(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
class LeetcodeContest341:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        k = maxn = 0
        for i, row in enumerate(mat):
            x = row.count(1)
            if x > maxn:
                k = i
                maxn = x
        return [k, maxn]
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        se = set()
        maxscr = 0
        res = divisors[0]
        co = collections.Counter(nums)
        for x in divisors:
            if x not in se:
                se.add(x)
                scr = sum(co[y] for y in co if y%x == 0)
                if scr > maxscr:
                    maxscr = scr
                    res = x
                elif scr == maxscr:
                    res = min(res, x)
        return res
    def addMinimum(self, word: str) -> int:
        n = len(word)
        j = -1
        temp = 'abc'*50
        for i in range(n):
            j += 1
            while temp[j] != word[i]:
                j += 1
        while temp[j] != 'c':
            j += 1
        return j + 1 - n
class LeetcodeContest342:
    def sumOfMultiples(self, n: int) -> int:
        res = 0
        for i in range(1,n+1):
            if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
                res += 1
        return res
    def getSubarrayBeauty(self, nums: List[int], k: int, x: int) -> List[int]:
        n = len(nums)
        co = [0] * 101
        res = []
        # for i in range(n-k+1):
        #     ns = heapq.nsmallest(x, nums[i:i+k])
        #     res.append(ns[-1] if ns[-1] < 0 else 0)
        for i in range(n):
            co[nums[i]] += 1
            if i >= k-1:
                cnt = 0
                for j in range(-50,0):
                    cnt += co[j]
                    if cnt >= x:
                        res.append(j)
                        break
                if cnt < x:
                    res.append(0)
                co[nums[i-k+1]] -= 1
        return res
    def minOperations(self, nums: List[int]) -> int:
        ones = nums.count(1)
        if ones:
            return len(nums)-ones
        diff = math.inf
        for i in range(len(nums)):
            g = nums[i]
            for j in range(i+1, len(nums)):
                g = math.gcd(g, nums[j])
                if g == 1:
                    diff = min(diff, j-i)
        return -1 if diff == math.inf else diff + len(nums) - 1
class LeetcodeContest343:
    def isWinner(self, player1: List[int], player2: List[int]) -> int:
        boost = 0
        s1 = s2 = 0
        for v in player1:
            s1 += v*2 if boost else v
            if boost > 0:
                boost -= 1
            if v == 10:
                boost = 2
        boost = 0
        for v in player2:
            s2 += v*2 if boost else v
            if boost > 0:
                boost -= 1
            if v == 10:
                boost = 2
        return 1 if s1 > s2 else 2 if s1 < s2 else 0
    def firstCompleteIndex(self, arr: List[int], mat: List[List[int]]) -> int:
        dic = {}
        m, n = len(mat), len(mat[0])
        for i in range(m):
            for j in range(n):
                dic[mat[i][j]] = (i,j)
        row, col = [0]*m, [0]*n
        for i in range(len(arr)):
            x, y = dic[arr[i]]
            row[x] += 1
            col[y] += 1
            if row[x] >= n or col[y] >= m:
                return i
        return m*n-1
    def minimumCost(self, start: List[int], target: List[int], specialRoads: List[List[int]]) -> int:
        #https://leetcode.com/problems/minimum-cost-of-a-path-with-special-roads/description/
        # Dijkstra algorithm
        specialRoads = [[a, b, c, d, x] for a, b, c, d, x in specialRoads if x < abs(a - c) + abs(b - d)]
        dist = {(start[0], start[1]): 0}
        heap = [(0, start[0], start[1])]
        while len(heap) > 0:
            currdist, x, y = heapq.heappop(heap)
            for a, b, c, d, cost in specialRoads:
                if dist.get((c, d), float('inf')) > currdist + abs(x - a) + abs(y - b) + cost:
                    dist[(c, d)] = currdist + abs(x - a) + abs(y - b) + cost
                    heapq.heappush(heap, (dist[(c, d)], c, d))
        res = abs(target[0] - start[0]) + abs(target[1] - start[1])
        for a, b, c, d, cost in specialRoads:
            res = min(res, dist.get((c, d), float('inf')) + abs(target[0] - c) + abs(target[1] - d))
        return res
class LeetcodeContest344:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ld, rd = [0]*n, [0]*n
        se1, se2 = set(), set()
        for i in range(n):
            if nums[i] not in se1:
                se1.add(nums[i])
            ld[i] = len(se1)
            if nums[-i-1] not in se2:
                se2.add(nums[-i-1])
            rd[-i - 1] = len(se2)
        res = []
        rd.append(0)
        for i in range(n):
            res.append(ld[i] - rd[i+1])
        return res
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        res = []
        adj = 0
        nums = [0]*n
        for q in queries:
            i, k = q[0], q[1]
            if nums[i] > 0:
                adj -= int(i>0 and nums[i-1]==nums[i]) + int(i < n-1 and nums[i]==nums[i+1])
            adj += int(i>0 and nums[i-1]==k) + int(i < n-1 and k==nums[i+1])
            nums[i] = k
            res.append(adj)
        return res
    def minIncrements(self, n: int, cost: List[int]) -> int:
        self.res = 0
        def helper(i):
            if 2*i+2 <= n - 1:
                helper(i+i+1)
                helper(i+i+2)
                self.res += abs(cost[2 * i + 1] - cost[2 * i + 2])
                cost[i] += max(cost[2 * i + 1], cost[2 * i + 2])
        helper(0)
        return self.res
class FrequencyTracker:
    def __init__(self):
        self.co = collections.Counter()
        self.freq = collections.defaultdict(set)
    def add(self, number: int) -> None:
        self.co[number] += 1
        self.freq[self.co[number]].add(number)
        if self.co[number] > 1:
            self.freq[self.co[number]-1].remove(number)
    def deleteOne(self, number: int) -> None:
        if self.co[number] > 0:
            self.co[number] = max(0, self.co[number]-1)
            self.freq[self.co[number]+1].remove(number)
            if self.co[number] > 0:
                self.freq[self.co[number]].add(number)
    def hasFrequency(self, frequency: int) -> bool:
        return len(self.freq[frequency]) > 0

class LeetcodeContest345:
    def circularGameLosers(self, n: int, k: int) -> List[int]:
        i = 1
        turn = 0
        se = set()
        while i not in se:
            se.add(i)
            turn += 1
            i = (i-1+turn*k)%n+1
        return [x for x in range(1,n+1) if x not in se]
    def doesValidArrayExist(self, derived: List[int]) -> bool:
        #return derived.count(1) & 1 != 1
        return sum(derived) & 1 == 0
    def maxMoves(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        valid = [[False]*n for _ in range(m)]
        for i in range(m):
            valid[i][0] = True
        for j in range(1, n):
            flag = False
            for i in range(m):
                x = grid[i][j]
                valid[i][j] = i > 0 and valid[i-1][j-1] and x > grid[i-1][j-1] \
                              or valid[i][j-1] and x > grid[i][j-1] \
                              or i < m-1 and valid[i+1][j-1] and x > grid[i+1][j-1]
                if valid[i][j]:
                    flag = True
            if not flag:
                # print(valid)
                return j-1
        # for row in grid:
        #     print(row)
        # for row in valid:
        #     print(row)
        return j
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        ed = collections.defaultdict(set)
        visit = set()
        for e in edges:
            ed[e[0]].add(e[1])
            ed[e[1]].add(e[0])
        for v in ed:
            ed[v].add(v)
        res = 0
        for i in range(n):
            if i not in ed:
                visit.add(i)
                res += 1
            elif i not in visit:
                visit.update(ed[i])
                flag = True
                for j in ed[i]:
                    if ed[j] != ed[i]:
                        flag = False
                        break
                if flag:
                    res += 1
        return res

class LeetcodeContest346:
    def minLength(self, s: str) -> int:
        while ('AB' in s or 'CD' in s):
            i = s.find('AB')
            if i > -1:
                s = s[:i] + s[i+2:]
            i = s.find('CD')
            if i > -1:
                s = s[:i] + s[i+2:]
        return len(s)
    def makeSmallestPalindrome(self, s: str) -> str:
        sli = list(s)
        n = len(s)
        for i in range(n//2):
            sli[i] = sli[n-i-1] = min(sli[i], sli[n-i-1])
        return ''.join(sli)
    def punishmentNumber(self, n: int) -> int:
        res = 0
        for x in range(1,n+1):
            st = str(x*x)
            dp = collections.defaultdict(set)
            for i in range(len(st)):
                dp[i].add(int(st[:i+1]))
                for j in range(i):
                    for k in dp[j]:
                        v = k+int(st[j+1:i+1])
                        dp[i].add(v)
            if x in dp[len(st)-1]:
                res += x*x
        return res
class LeetcodeContest347:
    def minimumCost(self, s: str) -> int:
        n = len(s)
        return sum(min(i, n - i) for i in range(1, n) if s[i] != s[i - 1])
class LeetcodeContest348:
    def minimizedStringLength(self, s: str) -> int:
        return len(collections.Counter(s))
    def semiOrderedPermutation(self, nums: List[int]) -> int:
        n = len(nums)
        i,j = nums.index(1), nums.index(n)
        if i < j:
            res = i-1+n-j
        else:
            res = i-1+n-j-1
        return res
    def matrixSumQueries(self, n: int, queries: List[List[int]]) -> int:
        res = 0
        row, col = set(), set()
        for q in queries[::-1]:
            if q[0] == 0:
                if q[1] not in row:
                    row.add(q[1])
                    res += q[2]*(n-len(col))
            else:
                if q[1] not in col:
                    col.add(q[1])
                    res += q[2]*(n-len(row))
        return res
class LeetcodeContest349:
    def smallestString(self, s: str) -> str:
        l = r = -1
        for i, c in enumerate(s):
            if c != 'a' and l == -1:
                l = i
            if c == 'a' and l != -1:
                r = i - 1
                break
        if l == -1:
            return s[:-1]+'z'
        elif r == -1:
            r = len(s)-1
        s1 = list(s)
        for i in range(l, r+1):
            s1[i] = chr(ord(s1[i])-1)
        return ''.join(s1)
class LeetcodeContest350:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        mi = mainTank
        while mainTank >= 5 and additionalTank > 0:
            add = mainTank // 5
            mi += min(add, additionalTank)
            mainTank = min(add, additionalTank) + mainTank % 5
            additionalTank -= add
        return mi*10
    def findValueOfPartition(self, nums: List[int]) -> int:
        nums.sort()
        res = float('inf')
        for i in range(len(nums)-1):
            res = min(res, nums[i+1]-nums[i])
        return res
    def specialPerm(self, nums: List[int]) -> int:
        #https://leetcode.com/problems/special-permutations/solutions/3650486/c-java-python3-top-down-bitmask-dp/
        n, MOD = len(nums), 10 ** 9 + 7
        @functools.cache
        def dfs(prev, mask):
            if mask == (1 << n) - 1:
                return 1
            count = 0
            for i in range(n):
                if not (mask & (1 << i)) and (nums[i] % prev == 0 or prev % nums[i] == 0):
                    count += dfs(nums[i], mask | (1 << i))
            return count % MOD
        return dfs(1, 0)
    def paintWalls(self, cost: List[int], time: List[int]) -> int:
        #https://leetcode.com/problems/painting-the-walls/solutions/3650707/java-c-python-7-lines-knapsack-dp/
        n = len(cost)
        dp = [0] + [math.inf] * n
        for c, t in zip(cost, time):
            for j in range(n, 0, -1):
                dp[j] = min(dp[j], dp[max(j - t - 1, 0)] + c)
        return dp[n]

# from functools import cmp_to_key
# def cmp(x,y):
#     if x>y:
#         return -1
#     if x<y:
#         return 1
#     return 0
# print(sorted([2,3,1,5,4],key=cmp_to_key(cmp)))
so = LeetcodeContest345()
#print(so.minCost([84,80,43,8,80,88,43,14,100,88],[32,32,42,68,68,100,42,84,14,8]))
#so = Rakuten230531().mainMoneyForward01(['1000 600 250 100','2','10:25 1500','23:40 2001'])
print(so.maxMoves([[187,167,209,251,152,236,263,128,135],[267,249,251,285,73,204,70,207,74],[189,159,235,66,84,89,153,111,189],[120,81,210,7,2,231,92,128,218],[193,131,244,293,284,175,226,205,245]]))

print(100 and 200)
dic = {1:2,2:3,3:4}
se1, se2 = {1,2,3}, {1,1,2,3}
print(se1.update(se2),se1)
f = 1
a = [x if x > 90 else 89 for x in range(100) if x > 80]
print('abcc'.index('c'))




