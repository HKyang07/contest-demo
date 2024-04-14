import functools
import sys
import collections
import heapq

def main(lines):
    # このコードは標準入力と標準出力を用いたサンプルコードです。
    # このコードは好きなように編集・削除してもらって構いません。
    # This is a sample code to use stdin and stdout.
    # Edit and remove this code as you like.
    for i, v in enumerate(lines):
        #print(f"line[{i}]: {v}")
        if i == 0:
            n = int(v)
        else:
            nums = v.split(' ')
            nums = [int(x)-1 for x in nums]
            parent = [0] + nums
            sons = [set() for _ in range(n)]
            for j in range(1, n):
                sons[parent[j]].add(j)
    @functools.cache
    def levelSons(node, level):
        if level <= 1:
            return len(sons[node])+1
        curr = 1
        for s in sons[node]:
            curr += levelSons(s, level-1)
        return curr
    print(sons)
    print(parent)
    res = [0]*n
    for i in range(n):
        res[i] += levelSons(i, 3)
        if parent[i] != i:
            res[i] += levelSons(parent[i], 2) - levelSons(i, 1)
        if parent[parent[i]] != parent[i]:
            res[i] += levelSons(parent[parent[i]], 1) - 1
        if parent[parent[parent[i]]] != parent[parent[i]]:
            res[i] += 1
    print(res)

if __name__ == '__main__':
    lines = ['7','1 1 2 2 3 3']
    lines = ['18', '1 1 3 4 1 2 5 4 9 1 3 11 5 14 14 2 6']
    # for l in sys.stdin:
    #     lines.append(l.rstrip('\r\n'))
    #     break
    main(lines)