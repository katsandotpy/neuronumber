num = [
    '111101101101111',
    '001001001001001',
    '111001111100111',
    '111001111001111',
    '101101111001001',
    '111100111001111',
    '111100111101111',
    '111001001001001',
    '111101111101111',
    '111101111001111'
]

w = '1'*15

number = 8

r = 8



def calcR(s, w, R = 0):

    for i in range(15):
        print(s, w)
        R += int(s[i]) * int(w[i])
    print(R)
    return R


def raspozn(r, summR, s, w, number=number):
    if summR>=r and s==number:
        print("цифра", num.index(s), "R", r, "++")
        return w
    elif summR>=r and s!=number:
        print("цифра", num.index(s), "R", r, "+-, w-1")
        w = minus(s, w)
        return w
    elif summR<r and s==number:
        print("цифра", num.index(s), "R", r, "-+, w+1")
        w = plus(s, w)
        return w
    elif summR<r and s!=number:
        print("цифра", num.index(s), "R", r, "--")
        return w


def plus(s, w):
    res = ''
    for i in range(w):
        if int(s[i]) > 0 and int(w[i]) != 0:
            res += str(int(w[i]) + 1)
        else:
            res += str(int(w[i]))

    return res

def minus(s, w):
    res = ''
    for i in range(int(w)):
        if int(s[i])>0 and int(w[i])!=0:

            res += str(int(w[i])-1)
        else:
            res += str(int(w[i]))


    return res

for i in range(len(num)):
    s = num[i]
    R = calcR(s, w)
    w = raspozn(r, R, s, w)


