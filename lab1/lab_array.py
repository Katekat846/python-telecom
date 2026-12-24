# 4.1.2: ввод N чисел и сортировка по возрастанию
import numpy as np

n = int(input("N = "))
a = np.array([float(input(f"a[{i}] = ")) for i in range(n)])
print("Исходный массив:", a)
print("По возрастанию:", np.sort(a))
