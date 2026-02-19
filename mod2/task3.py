s = input()
a_str, b_str, c_str = "", "", ""
parts = []
current = ""
for char in s:
    if char == ' ':
        if current != "":
            parts.append(current)
            current = ""
    else:
        current += char
if current != "":
    parts.append(current)

a = int(parts[0])
b = int(parts[1])
c = int(parts[2])

if a <= b:
    if a <= c:
        min_val = a
        if b <= c:
            mid = b
            max_val = c
        else:
            mid = c
            max_val = b
    else:
        min_val = c
        mid = a
        max_val = b
else:
    if b <= c:
        min_val = b
        if a <= c:
            mid = a
            max_val = c
        else:
            mid = c
            max_val = a
    else:
        min_val = c
        mid = b
        max_val = a

print(mid)