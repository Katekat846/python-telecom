# 4.1.3: сумма N членов ряда. Ряд задаёт преподаватель - меняйте функцию term
def term(k):
    return 1 / k ** 2

n = int(input("N = "))
s = 0
for k in range(1, n + 1):
    s += term(k)
    print(f"член {k}: {term(k):.6f}   сумма: {s:.6f}")
