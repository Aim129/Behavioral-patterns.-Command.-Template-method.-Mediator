from abc import ABC, abstractmethod

class Beverage(ABC):
    def prepare(self):
        self.boil_water()
        self.brew()
        self.pour_in_cup()
        if self.customer_wants_condiments():
            self.add_condiments()

    def boil_water(self):
        print(" Кипятим воду")

    def pour_in_cup(self):
        print(" Наливаем напиток в кружку")

    @abstractmethod
    def brew(self):
        pass

    @abstractmethod
    def add_condiments(self):
        pass

    def customer_wants_condiments(self):
        answer = input("Добавить добавки (y/n)? ").strip().lower()
        return answer == 'y'

class Tea(Beverage):
    def brew(self):
        print(" Завариваем чай")

    def add_condiments(self):
        print(" Добавляем лимон")

class Coffee(Beverage):
    def brew(self):
        print(" Завариваем кофе")

    def add_condiments(self):
        print(" Добавляем сахар и молоко")

class HotChocolate(Beverage):
    def brew(self):
        print(" Растапливаем шоколад и смешиваем с молоком")

    def add_condiments(self):
        print(" Добавляем сливки и маршмеллоу")

if __name__ == "__main__":
    print("\n--- Приготовим чай ---")
    tea = Tea()
    tea.prepare()

    print("\n--- Приготовим кофе ---")
    coffee = Coffee()
    coffee.prepare()

    print("\n--- Приготовим горячий шоколад ---")
    cocoa = HotChocolate()
    cocoa.prepare()
