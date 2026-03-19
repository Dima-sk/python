N = int(input("Введите количество имен: "))

names = []
for i in range(N):
    name = input(f"Введите имя {i + 1}: ")
    names.append(name)

uni = []
for name in names:
    if not any(len(uni_name) == len(name) for uni_name in uni):
        uni.append(name)

print("\nИсходный список names:", names)
print("Список uni (имена разной длины):", uni)