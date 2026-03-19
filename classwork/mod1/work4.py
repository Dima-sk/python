input_string = input("Введите фразы через ';': ")

words= [phrase.strip() for phrase in input_string.split(';')]

lengths = [len(phrase.split()) for phrase in words]

# Вывод обоих списков
print("Исходный список фраз:", words)
print("Список lengths (количество слов):", lengths)