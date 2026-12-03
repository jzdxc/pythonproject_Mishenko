# Дан целочисленный список A размера 10.
# Вывести порядковый номер последнего из тех его элементов AK, которые удовлетворяют двойному неравенству A1 < AK < A10.
# Если таких элементов нет, то вывести 0.
import random
def find_last_index(arr):
    last_pos = 0
    i = 0
    while i < len(arr):
        if arr[0] < arr[i] < arr[-1]:
            last_pos = i + 1
        i += 1
    return last_pos
while True:
    try:
        list_a = [random.randint(1, 20) for _ in range(10)]
        result = find_last_index(list_a)
        print("Исходный список A:", list_a)
        print("Порядковый номер последнего подходящего элемента:", result)
        break
    except Exception as error:
        print(f"Произошла ошибка: {error}")
        break
