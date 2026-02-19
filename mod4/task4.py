def can_form_palindrome(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1

    odd_count = 0
    odd_char = ''
    for char, count in freq.items():
        if count % 2 == 1:
            odd_count += 1
            odd_char = char
        if odd_count > 1:
            return None

    half = []
    for char, count in freq.items():
        half.extend([char] * (count // 2))

    left_half = ''.join(half)
    right_half = left_half[::-1]
    if odd_count == 1:
        return left_half + odd_char + right_half
    else:
        return left_half + right_half

s = input().strip()
result = can_form_palindrome(s)
if result is not None:
    print(result)
else:
    print("Невозможно составить палиндром")