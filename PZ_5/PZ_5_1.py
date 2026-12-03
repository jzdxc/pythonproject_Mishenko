# Составить программу, в которой функция генерирует четырехзначное число и определяет, есть ли в числе одинаковые цифры.
import random
def check_duplicate_digits():
    number = random.randint(1000, 9999)
    num_str = str(number)
    has_duplicates = len(set(num_str)) < len(num_str)
    return number, has_duplicates
while True:
    try:
        generated_number, result = check_duplicate_digits()
        print(f"Сгенерированное число: {generated_number}")
        if result:
            print("В числе нет одинаковые цифры.")
        else:
            print("В числе нет одинаковых цифр (все цифры разные).")
        break
    except Exception as error:
        print(f"Произошла ошибка: {error}")
        break