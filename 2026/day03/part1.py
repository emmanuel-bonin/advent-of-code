import os
from time import sleep

map = []

f = open("input.txt", "r")
for l in f.readlines():
    map.append(l.replace("\n", ""))
f.close()
width = len(map)
height = len(map[0])

def print_found_square(startx, starty, sq_w):
    os.system("clear")
    for i in range(4):
        for y in range(height):
            for x in range(width):
                if i == 0 and x == startx and y == starty:
                    os.write(1, b"\033[1m\033[31m#\033[0m\033[0m")
                elif i == 1 and ((x == startx and y == starty) or (x == startx+sq_w and y == starty)):
                    os.write(1, b"\033[1m\033[31m#\033[0m\033[0m")
                elif i == 2 and ((x == startx and y == starty) or (x == startx+sq_w and y == starty) or (x == startx+sq_w and y == starty+sq_w)):
                    os.write(1, b"\033[1m\033[31m#\033[0m\033[0m")
                elif i == 3 and ((x == startx and y == starty) or (x == startx+sq_w and y == starty) or (x == startx+sq_w and y == starty+sq_w) or (x == startx and y == starty+sq_w)):
                    os.write(1, b"\033[1m\033[31m#\033[0m\033[0m")
                else:
                    os.write(1, b"#" if map[y][x] == "#" else b".")
            os.write(1, b"\n")
        sleep(0.75)
        os.system("clear")

def detect_squares(x, y, sq_w):
    # funny-to-write one-liner
    # return 0 if x == width or x + sq_w >= width or y == height or y + sq_w >= height else ((1 if map[y][x + sq_w] == "#" and map[y + sq_w][x + sq_w] == "#" and map[y + sq_w][x] == "#" else 0) + detect_squares(x, y, sq_w + 1))
    if x == width or x + sq_w >= width or y == height or y + sq_w >= height:
        return 0
    if map[y][x + sq_w] == "#" and map[y + sq_w][x + sq_w] == "#" and map[y + sq_w][x] == "#":
        print_found_square(x, y, sq_w)
        return 1 + detect_squares(x, y, sq_w + 1)
    return detect_squares(x, y, sq_w + 1)

res = 0
for y in range(height):
    for x in range(width):
       if map[y][x] == "#":
           res += detect_squares(x, y, 1)

print(res)
