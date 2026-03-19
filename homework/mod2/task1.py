s = input()
a_str, b_str = "", ""
found = False
for char in s:
    if char == ',':
        found = True
    elif not found:
        a_str += char
    else:
        b_str += char

a = int(a_str.strip())
b = int(b_str.strip())
print(a % b)