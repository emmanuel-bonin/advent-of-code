f = open("input.txt", "r")
waypoints = f.readline().replace('\n', '')
f.close()

map = 'roygbv'
res = 0
last_idx = 0
for w in waypoints:
    idx = map.index(w)
    if idx < last_idx:
        res += 6 - (last_idx - idx)
    elif idx == last_idx:
        res += 6
    else:
        res += idx - last_idx
    last_idx = idx

print(res)
