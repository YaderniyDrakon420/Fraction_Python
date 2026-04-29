# Створіть клас «Дріб».
# Збережіть у класі чисельник та знаменник.
# Реалізуйте конструктор
# Реалізуйте методи класу для введення-виведення даних.
# Також створіть методи класу для виконання арифметичних операцій (додавання, віднімання, множення, ділення і т.д.)
# зробіть це через перевантаження операторів
# __add__
# __sub__
# __mul__
# __truediv__ (/)
# __floordiv__ (//)

class Fraction:
    def __init__(self, numerator:int, denominator:int):
        self.__numerator = numerator
        self.__denominator = denominator
        if denominator == 0:
            raise ValueError("Знаменник не може бути 0")

    def __str__(self):
        return f"Дріб = {self.__numerator}/{self.__denominator}"

    def input_data(self):
        self.__numerator = int(input("Чисельник :"))
        self.__denominator = int(input("Знаменник :"))
        if self.__denominator == 0:
            raise ValueError("Знаменник не може бути 0")

    def __add__(self, other):
        new_numerator = self.__numerator * other.__denominator + other.__numerator * self.__denominator
        new_denominator = self.__denominator * other.__denominator
        return Fraction(new_numerator, new_denominator)

    def __sub__(self, other):
        new_numerator = self.__numerator * other.__denominator - other.__numerator * self.__denominator
        new_denominator = self.__denominator * other.__denominator
        return Fraction(new_numerator, new_denominator)

    def __mul__(self, other):
        new_numerator = self.__numerator * other.__numerator
        new_denominator = self.__denominator * other.__denominator
        return Fraction(new_numerator, new_denominator)

    def __truediv__(self, other):
        if other._Fraction__numerator == 0:
            raise ValueError("Ділення на 0 неможливе")

        new_numerator = self.__numerator * other.__denominator
        new_denominator = self.__denominator * other.__numerator
        return Fraction(new_numerator, new_denominator)


    def __floordiv__(self, other):
        if other._Fraction__numerator == 0:
            raise ValueError("Ділення на 0 неможливе")

        num = self.__numerator * other.__denominator
        den = self.__denominator * other.__numerator
        return num // den

f1 = Fraction(1, 1)
f2 = Fraction(1, 1)
print("Введи перший дріб:")
f1.input_data()
print("Введи другий дріб:")
f2.input_data()

print("Перша дробь:", f1)
print("Друга дробь:", f2)
print("Додавання:", f1 + f2)
print("Віднімання:", f1 - f2)
print("Множення:", f1 * f2)
print("Ділення:", f1 / f2)
print("Цілочисельне ділення:", f1 // f2)