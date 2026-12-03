map = []

f = open("input.txt", "r")
for l in f.readlines():
    map.append(l.replace("\n", ""))
f.close()
width = len(map)
height = len(map[0])

def detect_squares(x, y, sq_w):
    if x == width or x + sq_w >= width or y == height or y + sq_w >= height:
        return 0
    if map[y][x + sq_w] == "#" and map[y + sq_w][x + sq_w] == "#" and map[y + sq_w][x] == "#":
        return 1 + detect_squares(x, y, sq_w + 1)
    return detect_squares(x, y, sq_w + 1)

res = 0
for y in range(height):
    for x in range(width):
       if map[y][x] == "#":
           res += detect_squares(x, y, 1)

print(res)
