a = float(input())
perimeter = 4 * a
area = a * a
diagonal = a * 1.41421356237

def round2(x):
    return int(x * 100 + 0.5) / 100 if x >= 0 else int(x * 100 - 0.5) / 100

p = round2(perimeter)
ar = round2(area)
d = round2(diagonal)

def to_2dec(x):
    s = str(x)
    if '.' not in s:
        s += ".00"
    else:
        integer, fractional = s.split('.')
        fractional = fractional.ljust(2, '0')[:2]
        s = integer + '.' + fractional
    return s

print(f"{to_2dec(p)}, {to_2dec(ar)}, {to_2dec(d)}")