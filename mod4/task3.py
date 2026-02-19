def max_del(a, b):
    if b == 0:
        return a
    return max_del(b, a % b)

a, b = map(int, input().split())
print(max_del(a, b))