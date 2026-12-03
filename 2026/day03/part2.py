map = []

f = open("input.txt", "r")
for l in f.readlines():
    map.append(l.replace("\n", ""))
f.close()
width = len(map)
height = len(map[0])

def detect_squares(x, y, sq_w):
    if x == width or y == height or sq_w >= height or sq_w >= width:
        return 0

    count = 0
    for i in range(sq_w):
        x2 = x + (sq_w - i)
        y2 = y + i
        x3 = x2 - i
        y3 = y2 + (sq_w - i)
        x4 = x3 - (sq_w - i)
        y4 = y3 - i

        if (width > x2 >= 0 and
                height > y2 >= 0 and
                width > x3 >= 0 and
                height > y3 >= 0 and
                width > x4 >= 0 and
                height > y4 >= 0 and
                map[y2][x2] == "#" and
                map[y3][x3] == "#" and
                map[y4][x4] == "#"
        ):
            count += 1
    return count + detect_squares(x, y, sq_w + 1)

res = 0
for y in range(height):
    for x in range(width):
       if map[y][x] == "#":
           res += detect_squares(x, y, 1)

print(res)
