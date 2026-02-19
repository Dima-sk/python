s = input()

if s == "":
    print("Неверный ввод")
else:
    valid = True
    if s[0] == '-':
        valid = False
    elif s == "0":
        valid = False
    else:
        for ch in s:
            if ch < '0' or ch > '9':
                valid = False
                break

    if not valid:
        print("Неверный ввод")
    else:
        n = int(s)

        # 2
        if n == 0:
            bin_s = "0"
        else:
            bin_s = ""
            x = n
            while x > 0:
                bin_s = str(x % 2) + bin_s
                x //= 2

        # 8
        oct_s = ""
        x = n
        while x > 0:
            oct_s = str(x % 8) + oct_s
            x //= 8

        # 16
        hex_s = ""
        x = n
        while x > 0:
            r = x % 16
            if r < 10:
                hex_s = str(r) + hex_s
            else:
                hex_s = chr(ord('a') + r - 10) + hex_s
            x //= 16

        print(f"{bin_s}, {oct_s}, {hex_s}")