# Дан список размера N, все элементы которого, кроме первого, упорядочены по
# возрастанию. Сделать список упорядоченным, переместив первый элемент на новую
# позицию.
import random
def sort_first_element(arr):
    res = arr.copy()
    i = 0
    while i < len(res) - 1 and res[i] > res[i + 1]:
        res[i], res[i + 1] = res[i + 1], res[i]
        i += 1
    return res
while True:
    try:
        n = int(input("Введите размер списка N (N >= 2): "))
        if n < 2:
            print("Размер списка должен быть не меньше 2!\n")
            continue
        sorted_tail = sorted(random.randint(1, 50) for _ in range(n - 1))
        list_a = [random.randint(1, 50)] + sorted_tail
        sorted_list = sort_first_element(list_a)
        print("\nИсходный список:     ", list_a)
        print("Упорядоченный список:", sorted_list)
        break
    except ValueError:
        print("Ошибка: введите целое число!\n")