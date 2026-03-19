s = input()
parts = []
current = ""
for char in s:
    if char == '.':
        parts.append(current)
        current = ""
    else:
        current += char
if current != "":
    parts.append(current)

i = len(parts) - 1
while i >= 0:
    print(parts[i])
    i -= 1