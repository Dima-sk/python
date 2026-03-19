s = input().strip()
words = []
current = ""
for ch in s:
    if ch == ' ':
        if current != "":
            words.append(current)
            current = ""
    else:
        current += ch
if current != "":
    words.append(current)

result = ""
for word in words:
    result += word[-1]

print(result)