f = open("input.txt", "r")

cpts = {}
for line in f:
    line = line.replace("\n", "")
    if not line in cpts:
        cpts[line] = 1
    else:
        cpts[line] += 1
f.close()

most_commons = []
i = 0
while i < 3:
    max_k = ""
    max_v = 0
    for k, v in cpts.items():
        if v > max_v:
            max_k = k
            max_v = v
    most_commons.append(max_k)
    cpts.pop(max_k)
    i += 1

res = int(most_commons[0]) * int(most_commons[1]) * int(most_commons[2])
print(res)
