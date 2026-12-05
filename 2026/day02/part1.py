f = open("input.txt", "r")
waypoints = f.readline().replace('\n', '')
f.close()

map = 'roygbv'
res = 0
last_idx = 0
for w in waypoints:
    idx = map.index(w)
    res += len(map) - (last_idx - idx) if idx <= last_idx else idx - last_idx
    last_idx = idx

print(res)
