def check_num():
    num = list(map(int, input().split()))
    unique_num = set(num)
    if len(unique_num) == 1:
        print("Все числа равны")
    elif len(unique_num) == len(num):
        print("Все числа разные")
    else:
        print("Есть равные и неравные числа")

check_num()