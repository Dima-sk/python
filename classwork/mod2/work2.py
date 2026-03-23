import re


def find_emails(text):
    # fras@test.com invalid@ @wrong.com no-at-a.com user+name#tag@domain.co.ru
    pattern = r'\b[a-zA-Z0-9+_\#-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'

    emails = re.findall(pattern, text)

    unique_emails = []
    for email in emails:
        if email not in unique_emails:
            unique_emails.append(email)

    return unique_emails

text = input("Введите текст: ")

result = find_emails(text)

print("\nНайденные email-адреса:")
if result:
    for email in result:
        print(email)
else:
    print("Email-адреса не найдены")