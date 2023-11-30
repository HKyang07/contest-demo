import collections

def teamlab01():
    x = 387420489
    for i in range(48):
        x = int(x*0.8)
    print(x)
teamlab01()

def teamlab02():
    arr = [1,0,5]
    for i in range(39):
        arr.append(arr[-1]+arr[-3])
    print(arr[-1])
teamlab02()

def teamlab03():
    st = ''
    for i in range(26):
        st += chr(ord('A')+i)*(i+1)
    i = 0
    res = ''
    while i < len(st):
        res += st[i]
        i += 20
    print(res)
teamlab03()

def teamlab04():
    res = 0
    for i in range(1, 20000001):
        if i%3 != 0 and i%5 != 0:
            res += str(i).count('1')
    print(res)
teamlab04()

def teamlab05():
    s1 = [30*n for n in range(21)]
    s2 = [82*n for n in range(41)]
    s3 = [205*n for n in range(31)]
    se = set(s1+s2+s3)
    for i in s1:
        for j in s2:
            for k in s3:
                se.add(i+j+k)
    print(len(se)-1)
teamlab05()

def teamlab06():
    st = "1415926535897932384626433832795028841971693993751058209749445923078164" \
         "0628620899862803482534211706798214808651328230664709384460955058223172535" \
         "94081284811174502841027019385211055596446229489549303819644288109756659334" \
         "46128475648233786783165271201909145648566923460348610454326648213393607260" \
         "24914127372458700660631558817488152092096282925409171536436789259036001133" \
         "053054882046652138414695194151160943305727036575959195309218611738193261179" \
         "310511854807446237996274956735188575272489122793818301194912983367336244065" \
         "6643086021394946395224737190702179860943702770539217176293176752384674818467" \
         "6694051320005681271452635608277857713427577896091736371787214684409012249534" \
         "30146549585371050792279689258923542019956112129021960864034418159813629774771" \
         "30996051870721134999999837297804995105973173281609631859502445945534690830264" \
         "25223082533446850352619311881710100031378387528865875332083814206171776691473" \
         "03598253490428755468731159562863882353787593751957781857780532171226806613001" \
         "9278766111959092164201989"
    dic = collections.Counter()
    for i in range(len(st)-1):
        dic[st[i]+st[i+1]] += 1
    print(max(dic.items(),key=lambda x:x[1])[0])
teamlab06()

def teamlab07(num):
    roman = {
        1: "I", 4: "IV", 5: "V",
        9: "IX", 10: "X", 40: "XL", 50: "L",
        90: "XC", 100: "C", 400: "CD", 500: "D",
        900: "CM", 1000: "M"
    }
    le = 0
    for val in sorted(roman.keys(), reverse=True):
        while num >= val:
            num -= val
            le += len(roman[val])
    return le
res = 0
for x in range(1, 1001):
    if teamlab07(x) == 9:
        res += x
print(res)

def teamlab08():
    for i in range(1000, 10000):
        if len(str(i*728)) == 6 and len(set(str(i)+str(i*728))) == 10:
            print(i*728)
            break
teamlab08()

# I finished the question 9 after the time ended.
dir = ((1, 2), (2, 1), (-1, 2), (-2, 1), (-1, -2), (-2, -1), (1, -2), (2, -1))
visited = set()
res = set()
def teamlab09(x, y, times):
    visited.add((x, y, times))
    if times >= 20:
        res.add((x, y))
        return
    for d in dir:
        nx, ny = x+d[0], y+d[1]
        if -1 < nx < 50 and -1 < ny < 50 and (nx, ny, times+1) not in visited:
            teamlab09(nx, ny, times+1)
teamlab09(0, 0, 0)
print(len(res))

def teamlab10():
    pass