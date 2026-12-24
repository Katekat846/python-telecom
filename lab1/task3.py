numbers = [int(input(f"Число {i}: ")) for i in range(1, 4)]
print("Принадлежат [1, 3]:", [n for n in numbers if 1 <= n <= 3])
