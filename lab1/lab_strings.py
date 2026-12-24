# 4.1.4: все 12 вариантов
import re

v = int(input("Номер варианта (1-12): "))
s = input("Введите строку: ")
words = re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", s)

if v == 1:
    print("Слов на 'е':", sum(w.lower().startswith("е") for w in words))
elif v == 2:
    print(s.replace(":", "%"))
    print("Замен:", s.count(":"))
elif v == 3:
    print(s.replace(".", ""))
    print("Удалено:", s.count("."))
elif v == 4:
    print(s.replace("а", "о").replace("А", "О"))
    print("Замен:", s.lower().count("а"), " Символов:", len(s))
elif v == 5:
    print(s.lower())
elif v == 6:
    print(s.replace("а", "").replace("А", ""))
    print("Удалено:", s.lower().count("а"))
elif v == 7:
    half = len(s) // 2
    print(s[:half].replace("п", "*").replace("П", "*") + s[half:])
elif v == 8:
    print("Слов:", len(words))
elif v == 9:
    target = input("Какое слово искать? ").lower()
    print("Встречается раз:", [w.lower() for w in words].count(target))
elif v == 10:
    print(" ".join(w[:1].upper() + w[1:] for w in s.split()))
elif v == 11:
    runs = re.findall(r"н+", s.lower())
    print("Самая длинная цепочка 'н':", max(map(len, runs), default=0))
    print(s.replace("!", "."))
elif v == 12:
    print("Слова на 'я':", [w for w in words if w.lower().endswith("я")])
else:
    print("Нет такого варианта")
