class BankAccount:
    """Инкапсуляция: баланс скрыт внутри класса."""

    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self.__balance += amount

    def get_balance(self):
        return self.__balance


class Animal:
    """Базовый класс для наследования."""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} издаёт звук"


class Dog(Animal):
    def speak(self):
        return f"{self.name} лает"


class Cat(Animal):
    def speak(self):
        return f"{self.name} мяукает"


if __name__ == "__main__":
    account = BankAccount("123456", 1000)
    account.deposit(500)
    print("Баланс:", account.get_balance())

    # Полиморфизм: один вызов - разное поведение
    for animal in (Dog("Шарик"), Cat("Мурка")):
        print(animal.speak())
