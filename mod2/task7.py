s = input()
i = 0
while i < len(s) and s[i] != ',':
    i += 1

if i < len(s):
    string_part = s[:i]
    char_part = s[i+1:]
else:
    string_part = s
    char_part = ""

target_char = ""
for ch in char_part:
    if ch != ' ':
        target_char = ch
        break

count = 0
for ch in string_part:
    if ch == target_char:
        count += 1
    else:
        break

print(count)