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

class LineYahoo2312:
    def main(self, lines):
        # このコードは標準入力と標準出力を用いたサンプルコードです。
        # このコードは好きなように編集・削除してもらって構いません。
        # ---
        # This is a sample code to use stdin and stdout.
        # Edit and remove this code as you like.
        maze = []
        for i, v in enumerate(lines):
            # print("line[{0}]: {1}".format(i, v))
            if i == 0:
                m, n = v.split(' ')
                m, n = int(m), int(n)
                dis = [[(float('inf'), float('inf')) for i1 in range(n)] for j1 in range(m)]
                disw = [[(float('inf'), float('inf')) for i1 in range(n)] for j1 in range(m)]
            else:
                maze.append(v)
                if 'S' in v:
                    sx, sy = i - 1, v.find('S')
                    dis[sx][sy] = (0, 0)
                    disw[sx][sy] = (0, 0)
        # do Dijkstra for minimal distance first
        hp = [(0, 0, sx, sy)]  # distance, wall count, x pos, y pos
        direct = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        while hp:
            d, w, x, y = heapq.heappop(hp)
            if maze[x][y] == 'G':
                res1 = dis[x][y][0]
                break
            for di in direct:
                dx, dy = x + di[0], y + di[1]
                if -1 < dx < m and -1 < dy < n:
                    if maze[dx][dy] == '#':
                        if (d + w + 1, w + 1) < dis[dx][dy]:
                            dis[dx][dy] = (d + w + 1, w + 1)
                            heapq.heappush(hp, (d + w + 1, w + 1, dx, dy))
                    else:
                        if (d + 1, w) < dis[dx][dy]:
                            dis[dx][dy] = (d + 1, w)
                            heapq.heappush(hp, (d + 1, w, dx, dy))
        # do one more time Dijkstra but consider minimal wall count first
        hp = [(0, 0, sx, sy)]  # wall count, distance, x pos, y pos
        while hp:
            w, d, x, y = heapq.heappop(hp)
            if maze[x][y] == 'G':
                res2 = disw[x][y][1]
                break
            for di in direct:
                dx, dy = x + di[0], y + di[1]
                if -1 < dx < m and -1 < dy < n:
                    if maze[dx][dy] == '#':
                        if (w + 1, d + w + 1) < disw[dx][dy]:
                            disw[dx][dy] = (w + 1, d + w + 1)
                            heapq.heappush(hp, (w + 1, d + w + 1, dx, dy))
                    else:
                        if (w, d + 1) < disw[dx][dy]:
                            disw[dx][dy] = (w, d + 1)
                            heapq.heappush(hp, (w, d + 1, dx, dy))
        print(min(res1, res2))

LineYahoo2312().main(['3 3','S##','##.','#.G'])

class Restaurant:
    def __init__(self, name, x, y, close_time):
        self.name = name
        self.x, self.y = x, y
        self.close_time = close_time
        self.sales = [('2000-00-00 00:00', 0)]

class Driver:
    def __init__(self, name, x, y, available):
        self.name = name
        self.x, self.y = x, y
        self.available = available
        self.maxtime = float('inf')
        self.wages = [('2000-00-00 00:00', 0)]

class Delivery_System:
    def __init__(self):
        self.rests = dict()
        self.drivers = dict()
        self.feerank = [(0,300),(100,600),(1000,900),(10000,1200)]
    def set_available(self, time, name, x, y):
        if name in self.drivers:
            dri = self.drivers[name]
            dri.available = time
            dri.x, dri.y = x, y
        else:
            self.drivers[name] = Driver(name, x, y, time)
    def intimeslot(self, htime, slot):
        for s in slot:
            t1, t2 = s.split('-')
            if t1 <= htime < t2:
                return True
        return False
    def addtime(self, time, mins):
        date, htime = time.split(' ')
        y, m, d = [int(x) for x in date.split('-')]
        hour, minute = [int(x) for x in htime.split(':')]
        minute += mins
        c, minute = minute // 60, minute % 60
        if c:
            hour += c
            c, hour = hour // 24, hour % 24
        if c:
            month = [31,28+int(not y%4),31,30,31,30,31,31,30,31,30,31]
            d += c
            if d > month[m-1]:
                m, d = m+1, d-month[m-1]
            if m > 12:
                y, m = y+1, 1
        return '-'.join([str(y),str(m).zfill(2),str(d).zfill(2)])+' '+str(hour).zfill(2)+':'+str(minute).zfill(2)
    def getDis(self, x1, y1, x2, y2):
        return abs(int(x1)-int(x2))+abs(int(y1)-int(y2))
    def order(self, time:str, name, pay, x, y):
        date, htime = time.split(' ')
        r = self.rests[name]
        if self.intimeslot(htime, r.close_time):
            print(time, "ERROR CLOSED TIME")
            return 0
        person = None
        available = ""
        curr_min_time = float('inf')
        for p in self.drivers.values():
            if p.available:
                to_rest_time = int(self.getDis(p.x, p.y, r.x, r.y)/1000*6)
                arr_rest_time = self.addtime(time, to_rest_time)
                if self.intimeslot(arr_rest_time.split(' ')[1], r.close_time):
                    # if p.name == 'EXoV' and date == '2088-02-09':
                    #     print(arr_rest_time)
                    #     print(vars(r))
                    #     print(vars(p))
                    continue
                delivery_dis = self.getDis(p.x, p.y, r.x, r.y) + self.getDis(r.x, r.y, x, y)
                delivery_time = delivery_dis/1000*6
                if delivery_time > p.maxtime:
                    continue
                if delivery_time < curr_min_time:
                    curr_min_time = delivery_time
                    available = p.available
                    person = p
                elif delivery_time == curr_min_time and p.available < available:
                    available = p.available
                    person = p
        if person:
            person.available = 0
            dis = self.getDis(person.x, person.y, r.x, r.y) + self.getDis(r.x, r.y, x, y)
            fee = 0
            for rank in self.feerank[::-1]:
                if dis >= rank[0]:
                    fee = rank[1]
                    break
            person.wages.append((time, fee+person.wages[-1][1]))
            r.sales.append((time, int(pay)-fee+r.sales[-1][1]))
            print(time, person.name, fee)
        else:
            #print([vars(x) for x in self.drivers.values()])
            print(time, "ERROR NO DELIVERY PERSON")
    def set_unavailable(self, time, name):
        if name in self.drivers:
            if self.drivers[name].available:
                self.drivers[name].available = 0
            else:
                print(time, "ERROR CANNOT SET UNAVAILABLE")
    def set_max_time(self, time, name, maxtime):
        if name not in self.drivers:
            self.drivers[name] = Driver(name, 0, 0, 0)
        self.drivers[name].maxtime = int(maxtime)
    def calculate_sales(self, time, name, d1, t1, d2, t2):
        t1 = d1+' '+t1
        t2 = d2+' '+t2
        r = self.rests[name]
        sales = r.sales[bisect.bisect_left(r.sales, (t2, 0))-1][1] - r.sales[bisect.bisect_left(r.sales, (t1, 0))-1][1]
        print(time, 'SALES', sales)
        return 0
    def calculate_wages(self, time, name, d1, t1, d2, t2):
        t1 = d1+' '+t1
        t2 = d2+' '+t2
        dri = self.drivers[name]
        wages = dri.wages[bisect.bisect_left(dri.wages, (t2, 0))-1][1] - dri.wages[bisect.bisect_left(dri.wages, (t1, 0))-1][1]
        print(time, 'WAGES', wages)
        return 0
def main(lines):
    # このコードは標準入力と標準出力を用いたサンプルコードです。
    # このコードは好きなように編集・削除してもらって構いません。
    # ---
    # This is a sample code to use stdin and stdout.
    # Edit and remove this code as you like.
    sys = Delivery_System()
    task = {
        'set_available': sys.set_available,
        'order': sys.order,
        'set_max_delivery_time': sys.set_max_time,
        'set_unavailable': sys.set_unavailable,
        'calculate_sales': sys.calculate_sales,
        'calculate_wages': sys.calculate_wages
    }
    for i, v in enumerate(lines):
        if i == 0:
            m = int(v)
        elif i <= m:
            r = v.split(' ')
            sys.rests[r[0]] = Restaurant(r[0], r[1], r[2], r[3:])
        else:
            q = v.split(' ')
            time = q[0]+' '+q[1]
            task[q[2]](time, q[3], *q[4:])
    return 0

if __name__ == '__main__':
    lines = []
    for l in open('LY02.in'):
        lines.append(l.rstrip('\r\n'))
        if l.strip() == "Exit":
            break
    main(lines)
