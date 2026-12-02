f = open("input.txt", "r")
waypoints_raw = f.readline().replace('\n', '')
f.close()

map = 'roygbv'

def compute_dist(a, b):
    idx = map.index(b)
    last_idx = map.index(a)
    if idx < last_idx:
        return 6 - (last_idx - idx)
    elif idx == last_idx:
        return 6
    else:
        return idx - last_idx

waypoints = ""
start = 'r'
finished = False
while not finished:
    finished = True
    max_d = 0
    max_c = ''
    for c in waypoints_raw:
        finished = False
        d = compute_dist(start, c)
        if d > max_d:
            max_d = d
            max_c = c
        else:
            pass
    if not finished:
        waypoints += max_c
        idx = waypoints_raw.index(max_c)
        waypoints_raw = waypoints_raw[:idx] + waypoints_raw[idx+1:]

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
