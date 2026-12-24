# Часть 1: стоимость конфет (цикл for)
price = float(input("Цена 1 кг конфет: "))
for kg in range(1, 11):
    print(f"{kg} кг: {price * kg:.2f}")

# Часть 2: последовательность до нуля (цикл while), ноль не считается
total = 0
count = 0
n = int(input("Целое число (0 - конец): "))
while n != 0:
    total += n
    count += 1
    n = int(input("Целое число (0 - конец): "))
print("Сумма:", total)
print("Количество:", count)
