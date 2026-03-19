numbers = list(map(int, input("Введите числа через пробел: ").split()))

K = int(input("Введите число K: "))

num_mult = [num for num in numbers if num % K == 0]

print("\nИсходный список чисел:", numbers)
print(f"Числа, кратные {K}:", num_mult)