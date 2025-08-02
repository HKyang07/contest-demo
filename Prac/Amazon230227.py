import collections
import heapq
import itertools
import queue
import math
from typing import List, Dict

class Solution230211_Amazon:
    def balancedStringSplit(self, s: str) -> int:
        res, cnt = 0, 0
        for c in s:
            cnt += 1 if c == 'L' else -1
            if not cnt:
                res += 1
        return res
    def minimumDeletions(self, s: str) -> int:
        # https://leetcode.cn/problems/minimum-deletions-to-make-string-balanced/
        n = len(s)
        f = [0] * n
        res = 0 # can be compressed to space O(1)
        cnt = 0 if s[0] == 'a' else 1
        for i in range(1, n):
            if s[i] == 'b':
                cnt += 1
                f[i] = f[i-1]
            else:
                f[i] = min(cnt, f[i-1]+1)
        return f[-1]
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        #https://leetcode.cn/problems/find-all-groups-of-farmland/
        m, n = len(land), len(land[0])
        res = []
        visited = set()
        dirs = [(1,0), (0,1)]
        def dfs(x, y) -> (int, int):
            visited.add((x, y))
            x2, y2 = x, y
            for dir in dirs:
                nx, ny = x + dir[0], y + dir[1]
                if -1<nx<m and -1<ny<n and (nx, ny) not in visited and land[nx][ny] == 1:
                    tx, ty = dfs(nx, ny)
                    x2, y2 = max(x2, tx), max(y2, ty)
            return (x2, y2)
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1 and (i, j) not in visited:
                    i2, j2 = dfs(i, j)
                    res.append((i,j,i2,j2))
        return res
    def greatestLetter(self, s: str) -> str:
        res = ''
        albet = ['']*26
        for c in s:
            idx = ord(c) - ord('a') if c.islower() else ord(c) - ord('A')
            if albet[idx] == '':
                albet[idx] = c
            elif albet[idx] != c:
                res = max(res, c.upper())
        return res
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False
        if n == 1:
            return True
        while n > 1:
            if n % 3 != 0:
                return False
            else:
                n //= 3
        return True
    def validMountainArray(self, arr: List[int]) -> bool:
        updown = True
        if len(arr) < 3:
            return False
        # corner case!!!!!!!
        if arr[0] >= arr[1] or arr[-2] <= arr[-1]:
            return False
        for i in range(len(arr)-1):
            if arr[i] == arr[i+1]:
                return False
            if updown:
                if arr[i] > arr[i+1]:
                    updown = not updown
            elif arr[i] < arr[i+1]:
                return False
        return True
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        #https://leetcode.cn/company/mock-interview/0/
        shifts.sort()
        n = len(s)
        axis = [0] * (n+1)
        for sft in shifts:
            if sft[2] == 0:
                axis[sft[0]] -= 1
                axis[sft[1]+1] += 1
            elif sft[2] == 1:
                axis[sft[0]] += 1
                axis[sft[1]+1] -= 1
        sli = list(s)
        cur = 0
        for i in range(n):
            cur += axis[i]
            sli[i] = chr((ord(sli[i])-ord('a')+cur)%26+ord('a'))
        return ''.join(sli)
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        #给定三个字符串 s1、s2、s3，请你帮忙验证 s3 是否是由 s1 和 s2 交错 组成的。
        #两个字符串 s 和 t 交错 的定义与过程如下，其中每个字符串都会被分割成若干 非空 子字符串：
        if s3 == '':
            if s1 == s2 == '':
                return True
            else:
                return False
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        # 你有 k 个 非递减排列 的整数列表。找到一个 最小 区间，使得 k 个列表中的每个列表至少有一个数包含在其中。
        # 我们定义如果 b-a < d-c 或者在 b-a == d-c 时 a < c，则区间 [a,b] 比 [c,d] 小。
        # k = len(nums)
        # ndeq = []
        # ncnt = 0
        # for i in range(k):
        #     ncnt += len(nums[i])
        #     ndeq.append(collections.deque((x, i) for x in nums[i]))
        # heapq.heapify(ndeq)
        # co = collections.Counter()
        # res = [float('inf'), float('inf'), float('inf')]
        # arr = collections.deque()
        # while ndeq:
        #     deq = heapq.heappop(ndeq)
        #     item = deq.popleft()
        #     if deq:
        #         heapq.heappush(ndeq, deq)
        #     arr.append(item)
        #     co[item[1]] += 1
        #     if len(co) == k:
        #         while co[arr[0][1]] > 1:
        #             tmp = arr.popleft()
        #             co[tmp[1]] -= 1
        #         res = min(res, [arr[-1][0]-arr[0][0], arr[0][0], arr[-1][0]])
        # return res[1:]
        k = len(nums)
        numind = []
        for i in range(k):
            numind.extend([(x, i) for x in nums[i]]) # 如果能全取就直接拿来sort一下
        numind.sort()
        co = collections.Counter()
        res = [float('inf'), float('inf'), float('inf')]
        i = 0
        for j in range(len(numind)):
            co[numind[j][1]] += 1
            if len(co) == k:
                while co[numind[i][1]] > 1:
                    co[numind[i][1]] -= 1
                    i += 1
                res = min(res, [numind[j][0] - numind[i][0], numind[i][0], numind[j][0]])
        return res[1:]
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        m, n = len(s1), len(s2)
        f = [[False] * (n + 1) for _ in range(m + 1)]
        f[0][0] = True
        for j in range(1, n+1):
            f[0][j] = f[0][j-1] and s2[j-1] == s3[j-1]
        for i in range(1, m+1):
            f[i][0] = f[i-1][0] and s1[i-1] == s3[i-1]
        # 注意初始状态，需要一个“某一个数组取0个”的状态，所以只能增加1个状态位，长i+1了 ！！！！！
        for i in range(1, m+1):
            for j in range(1, n+1):
                # if i > 0:
                #     f[i][j] = f[i-1][j] and s1[i-1] == s3[i+j-1]
                # if j > 0:
                #     f[i][j] = f[i][j] or f[i][j-1] and s2[j-1] == s3[i+j-1]
                f[i][j] = (f[i-1][j] and s1[i-1] == s3[i+j-1]) or (f[i][j-1] and s2[j-1] == s3[i+j-1])
        return f[-1][-1]
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordSet = set(wordDict)
        n = len(s)
        f = [False] * n
        for j in range(n):
            for i in range(j+1):
                if f[j]:
                    break
                if s[i:j+1] in wordSet:
                    f[j] = f[i-1] if i > 0 else True
        return f[-1]
    def wordBreakII(self, s: str, wordDict: List[str]) -> List[str]:
        wordSet = set(wordDict)
        n = len(s)
        f = [[] for _ in range(n)]
        for j in range(n):
            for i in range(j+1):
                if s[i:j+1] in wordSet:
                    word = s[i:j+1]
                    if i == 0:
                        f[j].append(word)
                    else:
                        for sentence in f[i-1]:
                            f[j].append(sentence+' '+word)
        return f[-1]
    def strStr(self, haystack: str, needle: str) -> int:
        return haystack.find(needle)
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        regra = [[] for _ in range(n)]
        outdeg = [0]*n
        deq = collections.deque()
        res = []
        for i in range(n):
            outdeg[i] = len(graph[i])
            if not graph[i]:
                deq.append(i)
            for v in graph[i]:
                regra[v].append(i)
        while deq:
            v = deq.popleft()
            res.append(v)
            for i in regra[v]:
                outdeg[i] -= 1
                if outdeg[i] <= 0:
                    deq.append(i)
        return sorted(res)
    def largestVariance(self, s: str) -> int:
        se = set(s)
        if len(se) <= 1:
            return 0
        res = 0
        for a, b in itertools.permutations(se, 2):
            diff = 0
            diffwithb = float('-inf')
            for c in s:
                if c == a:
                    diff += 1
                    diffwithb += 1
                elif c == b:
                    diff -= 1
                    diffwithb = diff
                    if diff <= 0:
                        diff = 0  # 天秀，不僅DP捨棄了小於0的前序，還保留了至少-1的有b的前序
                if diffwithb > res:
                    res = diffwithb
        return res
    def totalStrength(self, strength: List[int]) -> int:
        n = len(strength)
        # left[i] 为左侧严格小于 strength[i] 的最近元素位置（不存在时为 -1）
        # right[i] 为右侧小于等于 strength[i] 的最近元素位置（不存在时为 n）
        left, right, st = [-1] * n, [n] * n, []
        for i, v in enumerate(strength): # 單調棧 mono stack
            while st and strength[st[-1]] >= v:
                right[st.pop()] = i
            if st:
                left[i] = st[-1]
            st.append(i)
        ss = list(itertools.accumulate(itertools.accumulate(strength, initial=0), initial=0))  # 前缀和的前缀和
        ans = 0 # 這題太誇張了
        for i, v in enumerate(strength):
            l, r = left[i] + 1, right[i] - 1  # [l, r]  左闭右闭
            tot = (i - l + 1) * (ss[r + 2] - ss[i + 1]) - (r - i + 1) * (ss[i + 1] - ss[l])
            ans += v * tot  # 累加贡献
        return ans % (10 ** 9 + 7)
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        n = len(username)
        usrdic = dict()
        for i in range(n):
            if username[i] not in usrdic:
                usrdic[username[i]] = []
            else:
                usrdic[username[i]].append((timestamp[i], website[i]))
        allpat = set()
        for k in usrdic:
            usrdic[k] = set(itertools.combinations([x[1] for x in sorted(usrdic[k])], 3))
            allpat.update(usrdic[k])
        curk = bestk = 0
        res = ()
        for pattern in allpat:
            curk = 0
            for k in usrdic:
                if pattern in usrdic[k]:
                    curk += 1
                    if curk > bestk:
                        bestk = curk
                        res = pattern
                    elif curk == bestk and pattern < res:
                        res = pattern
        return res
    def onesMinusZeros(self, grid: List[List[int]]) -> List[List[int]]:
        r = [0] * len(grid)
        c = [0] * len(grid[0])
        for i, row in enumerate(grid):  # for one row or column the value will be same, so traverse the row and column
            for j, x in enumerate(row):
                r[i] += 1 if grid[i][j] else -1 #x * 2 - 1
                c[j] += 1 if grid[i][j] else -1 #x * 2 - 1  # 1 -> 1, 0 -> -1
        for i, x in enumerate(r):
            for j, y in enumerate(c):
                grid[i][j] = x + y
        return grid
    def minimumPerimeter(self, neededApples: int) -> int:
        allApple = 0
        curSide = 0
        curk = 0 # side length
        corner = 0
        i = 1
        while allApple < neededApples:
            curSide += curk + 3 + corner*2
            allApple += curSide*4
            corner += 2
            curk += 2
            # allApple += 3 * i * 4 # i * 4+2 * i * 4   -> counting sum of i and 2 * i
            # allApple += (((2 * i) * (2 * i-1)) // 2-(i * (i+1)) // 2) * 8 # summation using (n * (n+1)) / 2   -> counting sum of all numbers between i and 2 * i
            # i += 1
            # print(allApple, allApple1)
        #return (i - 1) * 8
        return curk*4
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # 实际上最大公约数一定是其他的公约数的整数倍，所以你说的那种情况是不存在的。
        if str1 + str2 != str2 + str1 :
            return ''
        else:
            a, b = len(str1), len(str2)
            while b > 0:
                a, b = b, a % b
            return str1[:a]
    def countPairs(self, n: int, edges: List[List[int]]) -> int:
        self.father = list(range(n))
        self.count = [1] * n
        self.rank = [0] * n
        def find(x):
            if self.father[x] != x:
                self.father[x] = find(self.father[x])
            return self.father[x]
        def union(a,b):
            af, bf = find(a), find(b)
            if af != bf:
                # if self.rank[af] < self.rank[bf]:
                #     af, bf = bf, af
                self.father[bf] = af
                self.count[af] += self.count[bf]
                # if self.rank[af] == self.rank[bf]:
                #     self.rank[af] += 1
        for e in edges:
            union(e[0], e[1])
        root = []
        co = collections.Counter()
        for i in range(n):
            #co[find(i)] += 1
            if find(i) == i:
                root.append(self.count[i])
        res = 0
        acc = list(itertools.accumulate(root))
        for i in range(1, len(root)):
            #res += x * (n - x)
            res += root[i]*acc[i-1]
        #res //= 2
        return res
    def numDecodings(self, s: str) -> int:
        #https://leetcode.cn/problems/decode-ways/
        n = len(s)
        f = [0] * n
        if s[0] != '0':
            f[0] = 1
        for i in range(1, n):
            if s[i] != '0':
                f[i] += f[i-1]
            if s[i-1] != '0' and int(s[i-1:i+1]) < 27:
                if i <= 1:
                    f[i] += 1
                else:
                    f[i] += f[i-2]
        return f[-1]
    def canCross(self, stones: List[int]) -> bool:
        #https://leetcode.cn/problems/frog-jump/
        n = len(stones)
        f = [set() for _ in range(n)]
        f[0].add(1)
        for i in range(1, n):
            for j in range(i):
                diff = stones[i]-stones[j]
                if diff in f[j]:
                    f[i].update([diff-1, diff, diff+1])
        return len(f[-1]) > 0
    def minimumSwaps(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0
        minn, maxn, mini, maxi = 10**5+1, 0, 0, 0
        for i in range(n):
            if nums[i] < minn:
                minn = nums[i]
                mini = i
            if nums[i] >= maxn:
                maxn = nums[i]
                maxi = i
        res = mini + n - 1 - maxi
        if mini > maxi:
            res -= 1
        return res
    def reorderLogFiles(self, logs: List[str]) -> List[str]:
        lelog, dilog = [], []
        for log in logs:
            log = log.split(' ')
            if log[1].isalpha():
                lelog.append((log[1:], log[:1]))
            else:
                dilog.append(log)
        lelog.sort()
        print(lelog)
        res = []
        for item in lelog:
            res.append(' '.join(item[1]+item[0]))
        res.extend(' '.join(log) for log in dilog)
        return res
print((1,2)+(3,4))
a = [False,2]
print(-1 % 26)
a = [[(3,1), 2],[(1,2), 2],[(2,1)]]
heapq.heapify(a)
print(list(itertools.accumulate([1,2,3,10], initial=0)))
print(list(itertools.combinations([1],2)))
from enum import Enum
Month = Enum('Month', ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'))
# for name, member in Month.__members__.items():
#     print(name, '=>', member, ',', member.value)
class Color(Enum):
    Blue = 3
    Green = 2
    Red = 1
for x in Color:
    print(x)
print(Color.__members__.items())
from abc import ABCMeta, abstractmethod
print('{:0>10}'.format(123))
a = ([1,2],[3,4])
print(Solution230211_Amazon().reorderLogFiles(["dig1 8 1 5 1","let1 art zero can","dig2 3 6","let2 own kit dig","let3 art zero"]))
a = ['avc','av',""]
print(sorted(a))

class Solution:
    def hIndex(self, citations):
        citations.sort(reverse=True)
        for i in range(len(citations)):
            if i+1 > citations[i]:
                return i
        return i+1

print(Solution().hIndex([1,2,3,4,5,6,7,8,9,10]))