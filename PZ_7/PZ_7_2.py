# Дана строка, состоящая из русских слов, разделенных пробелами (одним или
# несколькими). Вывести строку, содержащую эти же слова, разделенные одним
# пробелом и расположенные в обратном порядке.
russian_letters = "абвгдеёжзийклмнопрстуфхцчшщъыьэюяАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
while True:
    try:
        source_str = input("Введите строку из русских слов, разделенных пробелами: ")
        if not source_str.strip():
            raise ValueError("Строка не должна быть пустой или состоять только из пробелов.")
        check_idx = 0
        while check_idx < len(source_str):
            char = source_str[check_idx]
            if char != " " and char not in russian_letters:
                raise ValueError("Строка должна содержать только русские буквы и пробелы.")
            check_idx += 1
        words = source_str.split()
        result_str = ""
        word_idx = len(words) - 1
        while word_idx >= 0:
            result_str += words[word_idx]
            if word_idx > 0:
                result_str += " "
            word_idx -= 1
        print("Исходная строка:", source_str)
        print("Результирующая строка:", result_str)
        break
    except ValueError as err:
        print(f"Ошибка ввода: {err} Попробуйте снова.\n")
    except Exception as err:
        print(f"Произошла непредвиденная ошибка: {err}")
        break

