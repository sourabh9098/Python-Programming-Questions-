def checkDistances(s , distance ):
    Frq = {}
    for i, c in enumerate(s):
        if c not in Frq:
            Frq[c] = i
        else:
            gap = i - Frq[c] - 1
            idx = ord(c) - ord('a')
            if gap != distance[idx]:
                return False
    return True

s = "abaccb"
distance = [1,3,0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

print(checkDistances(s , distance))

