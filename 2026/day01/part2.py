f = open("input.txt", "r")

cpts = {}
for line in f:
    line = line.replace("\n", "")
    if not line in cpts:
        cpts[line] = 1
    else:
        cpts[line] += 1
f.close()

least_commons = []
i = 0
while i < 3:
    min_k = ""
    min_v = 2147483648
    for k, v in cpts.items():
        if v < min_v:
            min_k = k
            min_v = v
    least_commons.append(min_k)
    cpts.pop(min_k)
    i += 1

res = int(least_commons[0]) * int(least_commons[1]) * int(least_commons[2])
print(res)
