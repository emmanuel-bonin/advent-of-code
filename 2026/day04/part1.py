f = open("example.txt", "r")
res = 0
rows = []
for l in f.readlines():
    rows.append(l.replace("\n", ""))
f.close()

def match_pattern(pattern, line):
    for i in range(len(line)):
        j = i
        if j >= len(pattern):
            j = i % len(pattern)
        if line[i] != "?" and line[i] != pattern[j]:
            return False
    return True

def count_instructions(pattern, idx, line):
    if idx >= len(line):
        return 1 if match_pattern(pattern, line) else 0
    if line[idx] == "?":
        if match_pattern(pattern + "r", line):
            return len(pattern + "r")
        if match_pattern(pattern + "o", line):
            return len(pattern + "o")
        if match_pattern(pattern + "y", line):
            return len(pattern + "y")
        if match_pattern(pattern + "g", line):
            return len(pattern + "g")
        if match_pattern(pattern + "b", line):
            return len(pattern + "b")
        if match_pattern(pattern + "v", line):
            return len(pattern + "v")

        cpt_r = count_instructions(pattern + "r", idx + 1, line)
        cpt_o = count_instructions(pattern + "o", idx + 1, line)
        cpt_y = count_instructions(pattern + "y", idx + 1, line)
        cpt_g = count_instructions(pattern + "g", idx + 1, line)
        cpt_b = count_instructions(pattern + "b", idx + 1, line)
        cpt_v = count_instructions(pattern + "v", idx + 1, line)
        return min(cpt_r, cpt_o, cpt_y, cpt_g, cpt_b, cpt_v)
    else:
        pattern += line[idx]
        if match_pattern(pattern, line):
            return len(pattern)
    return count_instructions(pattern, idx + 1, line)

for r in rows:
    cpt = count_instructions("", 0, r)
    res += cpt

print(res)
