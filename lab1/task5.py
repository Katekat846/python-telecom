s = input("Введите строку: ")
clean = "".join(c for c in s.lower() if c.isalnum())
print("Палиндром" if clean == clean[::-1] else "Не палиндром")
