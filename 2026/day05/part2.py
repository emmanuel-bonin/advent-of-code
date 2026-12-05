import math
import sys

sys.setrecursionlimit(10**6)

f = open("input.txt", "r")
lines = f.readlines()
buttons_line = lines[0].replace("\n", "")
f.close()

class AppendButton:
    value = 0

    def __init__(self, value):
        self.value = value
    def click(self, num):
        if num == 0:
            return self.value
        return int(str(num) + str(self.value))
    def __repr__(self):
        return f'[{self.value}]'
    @staticmethod
    def parse(s):
        value = int(s.replace("[", "").replace("]", ""))
        return AppendButton(value)

class MultButton:
    value = 0
    def __init__(self, value):
        self.value = value
    def click(self, num):
        return num * self.value
    def __repr__(self):
        return f'[*{self.value}]'
    @staticmethod
    def parse(s):
        value = int(s.replace("[", "").replace("*", "").replace("]", ""))
        return MultButton(value)


class DivButton:
    value = 0
    def __init__(self, value):
        self.value = value
    def click(self, num):
        return math.floor(num / self.value)
    def __repr__(self):
        return f'[/{self.value}]'
    @staticmethod
    def parse(s):
        value = int(s.replace("[", "").replace("/", "").replace("]", ""))
        return DivButton(value)

class ReplaceButton:
    valueA = 0
    valueB = 0
    def __init__(self, valueA, valueB):
        self.valueA = valueA
        self.valueB = valueB
    def click(self, num):
        n_str = str(num)
        n_str = n_str.replace(str(self.valueA), str(self.valueB))
        return int(n_str)
    def __repr__(self):
        return f'[{self.valueA}->{self.valueB}]'
    @staticmethod
    def parse(s):
        valueA = int(s.split('->')[0].replace("[", ""))
        valueB = int(s.split('->')[1].replace("]", ""))
        return ReplaceButton(valueA, valueB)

class OctButton:
    def __init__(self):
        pass
    def click(self, num):
        return int(oct(num)[2:])
    def __repr__(self):
        return '[oct]'

class BkspButton:
    def __init__(self):
        pass
    def click(self, num):
        if num > 9:
            return int(str(num)[:-1])
        return int(str(num))
    def __repr__(self):
        return '[bksp]'

buttons_raw = buttons_line.split(" ")
start_buttons = []
buttons = []

for b in buttons_raw:
    if "/" in b:
        buttons.append(DivButton.parse(b))
    elif "*" in b:
        buttons.append(MultButton.parse(b))
    elif "->" in b:
        buttons.append(ReplaceButton.parse(b))
    elif "bksp" in b:
        buttons.append(BkspButton())
    elif "oct" in b:
        buttons.append(OctButton())
    else:
        start_buttons.append(AppendButton.parse(b))
        buttons.append(AppendButton.parse(b))

computed = {}

def test_buttons(n, seq):
    if n not in computed:
        computed[n] = seq
    for b in buttons:
        new_n = b.click(n)
        if new_n == n or new_n > 9999 or new_n in computed:
            continue
        test_buttons(new_n, seq + [b])

for sb in start_buttons:
    computed[0] = [sb]
    test_buttons(sb.click(0), [sb])

res = 0
for k, v in computed.items():
    res += k
#     print(f'{k}:\t{v}')

print(res)
