# Дана строка. Преобразовать в ней все строчные буквы (как латинские, так и русские)
# в прописные, а прописные — в строчные.
# Задача 1 (Вариант 18): Изменение регистра букв в строке (с запретом на цифры)
while True:
    try:
        source_str = input("Введите строку (без цифр): ")
        if not source_str:
            raise ValueError("Строка не должна быть пустой.")
        result_str = ""
        index = 0
        while index < len(source_str):
            char = source_str[index]
            if char.isdigit():
                raise ValueError("Строка не должна содержать цифры.")
            if char.islower():
                result_str += char.upper()
            elif char.isupper():
                result_str += char.lower()
            else:
                result_str += char
            index += 1
        print("Исходная строка:", source_str)
        print("Результирующая строка:", result_str)
        break
    except ValueError as err:
        print(f"Ошибка ввода: {err} Попробуйте снова.\n")
    except Exception as err:
        print(f"Произошла непредвиденная ошибка: {err}")
        break
