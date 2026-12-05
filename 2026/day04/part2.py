from functools import *
import sys

sys.setrecursionlimit(10**6)

# r o y g b v

f = open("input.txt", "r")
res = 0
barcode = ''
for l in f.readlines():
    if l.startswith("#"):
        pass
    barcode += l.replace("\n", "")
f.close()

def match_pattern(pattern, line):
    s1 = pattern
    s2 = line
    while len(s1) < len(s2):
        s1 += s1
    if len(s1) > len(s2):
        s1 = s1[:len(s2)]
    for i in range(len(s1)):
        if s1[i] != "?" and s2[i] != "?" and s1[i] != s2[i]:
            return False
    return True

def count_instructions(barcode):
    i = 1
    pattern = barcode[0]
    while not match_pattern(pattern, barcode):
        pattern += barcode[i]
        i += 1
    return i

res = count_instructions(barcode)

print(res)
