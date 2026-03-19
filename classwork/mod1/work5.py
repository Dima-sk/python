prices = list(map(int, input("Введите цены через пробел: ").split()))

K = int(input("Введите число K (порог для скидки): "))

M = int(input("Введите число M (размер скидки): "))

discount = [p - (p // K) * M for p in prices]

print("\nЦены до скидки:", prices)
print("Цены после скидки:", discount)