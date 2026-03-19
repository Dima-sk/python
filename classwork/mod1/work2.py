import math

N = int(input("Введите число N: "))

numbers = list(range(N, N**2 + 1))

sqrt_numbers = [math.sqrt(num) for num in numbers]

print("\nСписок чисел от N до N^2:", numbers)
print("Список квадратных корней:", sqrt_numbers)