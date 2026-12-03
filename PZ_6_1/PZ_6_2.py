# Дано число R и список размера N. Найти два различных элемента списка, сумма
# которых наиболее близка к числу R, и вывести эти элементы в порядке возрастания
# их индексов (определение наиболее близких чисел - то есть такой элемент AK, для
# которого величина |AK - R| является минимальной).
import random
def find_closest_pair(arr, r):
    best_i, best_j = 0, 1
    min_diff = abs((arr[0] + arr[1]) - r)
    i = 0
    while i < len(arr) - 1:
        j = i + 1
        while j < len(arr):
            current_diff = abs((arr[i] + arr[j]) - r)
            if current_diff < min_diff:
                min_diff = current_diff
                best_i, best_j = i, j
            j += 1
        i += 1
    return arr[best_i], arr[best_j]
while True:
    try:
        n = int(input("Введите размер списка N (N >= 2): "))
        if n < 2:
            print("Размер списка должен быть не меньше 2!\n")
            continue
        r_val = float(input("Введите число R: "))
        list_a = [random.randint(-20, 20) for _ in range(n)]
        el1, el2 = find_closest_pair(list_a, r_val)
        print("\nИсходный список:", list_a)
        print(f"Два элемента, сумма которых ближе всего к {r_val}: {el1} и {el2}")
        break
    except ValueError:
        print("Ошибка: введите корректное число!\n")