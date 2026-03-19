s = input().strip()
zeros = 0
ones = 0
for ch in s:
    if ch == '0':
        zeros += 1
    elif ch == '1':
        ones += 1

if zeros == ones:
    print('yes')
else:
    print('no')