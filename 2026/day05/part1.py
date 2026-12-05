import math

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
    def __hash__(self):
        return hash('APPEND-' + str(self.value))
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
    def __hash__(self):
        return hash('MULT-' + str(self.value))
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
    def __hash__(self):
        return hash('DIV-' + str(self.value))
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
    def __hash__(self):
        return hash('REPLACE-' + str(self.valueA) + '-' + str(self.valueB))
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
    def __hash__(self):
        return hash('OCT')

class BkspButton:
    def __init__(self):
        pass
    def click(self, num):
        if num > 9:
            return int(str(num)[:-1])
        return int(str(num))
    def __repr__(self):
        return '[bksp]'
    def __hash__(self):
        return hash('BKSP')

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
    if len(seq) > 2:
        return
    for b in buttons:
        test_buttons(b.click(n), seq + [b])

for sb in start_buttons:
    test_buttons(0, [])

res = 0
for k, v in computed.items():
    res += k
    print(f'{k}:\t{v}')

print(res)
