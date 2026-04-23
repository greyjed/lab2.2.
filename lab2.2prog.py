from dataclasses import dataclass
from enum import Enum
from typing import Optional

class HealthStatus(Enum):
    HEALTHY = "Здоровий(а)"
    SICK = "Хворий(а)"
    QUARANTINE = "На карантині"

# Використання @dataclass для зберігання конфігураційних даних 
@dataclass
class ShelterConfig:
    shelter_name: str
    location: str
    max_capacity: int
 
class Animal:
    """Базовий клас тварини з інкапсуляцією та валідацією."""
    
    def __init__(self, name: str, age: int, status: HealthStatus = HealthStatus.HEALTHY):
        self.name = name
        self.age = age
        self._status = status
        self._is_adoptable = True

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value.strip():
            raise ValueError("Ім'я тварини не може бути порожнім!")
        self._name = value

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int):
        # Валідація віку ( від 0 до 30 років)
        if not (0 <= value <= 30):
            raise ValueError("Вік має бути в межах від 0 до 30 років!")
        self._age = value

    def __str__(self) -> str:
        status_text = "Доступно" if self._is_adoptable else "На карантині"
        return f"Тварина: {self.name}, Вік: {self.age}, Статус: {self._status.value} ({status_text})"

#  демонстрація спадкування
class Dog(Animal):
    def __str__(self) -> str:
        return f"[СОБАКА] {super().__str__()}"

# Блок демонстрації з введенням даних та try...except
if __name__ == "__main__":
    config = ShelterConfig("MSFA", "Вінниця, вул. Гонти 26Е ", 50)
    print(f"--- Ласкаво просимо до притулку '{config.shelter_name}' ---\n")

    try:
        u_name = input("Введіть ім'я собаки: ")
        u_age = int(input("Введіть вік собаки: "))

        # Створення об'єкта
        my_dog = Dog(u_name, u_age)
        print(f"\nУспішно створено: {my_dog}")

        # Інспекція внутрішнього стану об'єкта через vars()
        print("\nВнутрішній стан об'єкта (vars):")
        print(vars(my_dog))

        print("\nСпроба встановити некоректний вік (100 років)...")
        my_dog.age = 100

    except ValueError as e:
        print(f"Помилка валідації: {e}")
    except Exception as e:
        print(f"Виникла помилка: {e}")