s = input().strip()
allowed = "+0123456789"
result = ""
for ch in s:
    if ch in allowed:
        result += ch
print(result)