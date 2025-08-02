# ЗАДАЧА 1 — Класс Car
# 🇬🇧 English
# Create a class Car with variables brand, year, mileage.
# Add method drive(km) that increases mileage.
# Count total number of cars using a class variable total_cars.
# Example:
# car1 = Car("BMW", 2020, 10000)
# car1.drive(500)
# print(car1.mileage)  # 10500
# print(Car.total_cars)  # 1

# class car:
#     total_cars=0
#     def __init__(self,brand,year,milege):
#         self.brand=brand
#         self.year=year
#         self.milege=milege
#         car.total_cars+=1
#     def drive(self,km):
#         self.milege+=km
# car1 = car("BMW", 2020, 10000)
# car1.drive(500)
# print(car1.milege)  # 10500
# print(car.total_cars)  # 1

# car2=car("Range Rover",2020,20000)
# car2.drive(250)
# print(car2.milege)
# print("\n------------------------------------------------------------------------\n")
# print(f"Vsego mashin: {car.total_cars}")
# shud




#--------------------------------------------------------------------------------------------------------------------



# ЗАДАЧА 2 — Класс Student
# 🇷🇺 Русский
# Создай класс Student: name, список grades, методы add_grade(), average().
# Добавь class переменную school = "High School".
# Метод change_school(cls, new_name), и static метод is_passed(grade).
# Пример:
# s = Student("Ivan")
# s.add_grade(90)
# s.add_grade(70)
# print(s.average())  # 80.0
# print(Student.is_passed(50))  # False

# class Student:
#     school = "High School"

#     def __init__(self, name):
#         self.name = name
#         self.grades = []

#     def add_grade(self, grade):
#         self.grades.append(grade)

#     def average(self):
#        if len(self.grades)==0:
#            return 0
#        return sum(self.grades) / len(self.grades)

#     @classmethod
#     def change_school(cls, new_name):
#         cls.school = new_name

#     @staticmethod
#     def is_passed(grade):
#         return grade >= 60

# s = Student("Ivan")
# s.add_grade(90)
# s.add_grade(70)
# print(s.average())  # 80.0
# print(Student.is_passed(50))  # False   
# print(Student.is_passed(80)) 
# Student.change_school("Maktabi 9")
# print(f"Novaya shkola: {Student.school}")
# shud

# ----------------------------------------------------------------------------------------------------------


# ЗАДАЧА 3 — Класс BankAccount
# 🇷🇺 Русский
# Создай класс BankAccount с приватным balance, методами:
# deposit(), withdraw(), get_balance().
# Инкапсулируй данные.
# Пример:
# acc = BankAccount("Ali", 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())  # 1300

# class BankAccount:
#     def __init__(self, owner, initial_balance):
#         self.__owner = owner
#         self.__balance = initial_balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#         else:
#             print("Deposit amount must be positive")

#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Invalid withdrawal amount")

#     def get_balance(self):
#         return self.__balance
# acc = BankAccount("Ali", 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())  # 1300
# shud

# 🇬🇧 English
# Create BankAccount class with private balance, methods:
# deposit(), withdraw(), get_balance().
# Use encapsulation.
# Example:
# acc = BankAccount("Ali", 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())  # 1300


# ----------------------------------------------------------------------------------------------------------


# ЗАДАЧА 4 — Класс Employee → Manager
# 🇷🇺 Русский
# Класс Employee: имя, зарплата, метод get_info().
# Класс Manager — наследует Employee, добавляет поле department и переопределяет get_info().
# Пример:
# em = Employee("Ivan", 3000)
# mg = Manager("Anna", 5000, "IT")
# print(em.get_info())  # Ivan получает 3000
# print(mg.get_info())  # Anna получает 5000 и управляет IT

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def get_info(self):
#         return f"{self.name} Ivan earns {self.salary}"
    
# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department

#     def get_info(self):
#         return f"{self.name} earns {self.salary} and manages {self.department}"

# em = Employee("Ivan", 3000)
# mg = Manager("Anna", 5000, "IT")
# print(em.get_info())  # Ivan earns 3000
# print(mg.get_info())  # Anna earns 5000 and manages IT
# shud

# ---------------------------------------------------------------------------------------------------------->>

# 🇬🇧 English
# Fields: width and height. Methods: area(), perimeter(), is_square()
# Override __eq__ to compare areas.
# Example:
# r1 = Rectangle(5, 5)
# r2 = Rectangle(10, 2.5)
# print(r1 == r2)  # True

# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

#     def perimeter(self):
#         return 2 * (self.width + self.height)

#     def is_square(self):
#         return self.width == self.height

#     def __eq__(self, other):
#         if isinstance(other, Rectangle):
#             return self.area() == other.area()
# r1 = Rectangle(5, 5)
# r2 = Rectangle(10, 2.5)
# print(r1 == r2)  # True
# print(r1.area())  # 25
# shud

#--------------------------------------------------------------------------------------------------------------------


# ЗАДАЧА 6 — Класс Figure → Circle, Square
# 🇷🇺 Русский
# Создай базовый класс Figure с методом area(). Подклассы Circle(radius) и Square(side) реализуют area().
# Пример:
# figures = [Circle(2), Square(3)]
# for f in figures:
#     print(f.area())


# 🇬🇧 English
# Create base class Figure with method area(). Subclasses Circle(radius) and Square(side) implement area().
# Example:
# figures = [Circle(2), Square(3)]
# for f in figures:
#     print(f.area())


# class Figure:

#     def area(self):
#         pass

# class Circle(Figure):

#     def init(self,radius):
#         super().init()
#         self.radius=radius

#     def area(self):
#         return 3.14 * self.radius ** 2
    
# class Square(Figure):

#     def init(self,side):
#         super().init()
#         self.side=side

#     def area(self):
#         return self.side ** 2

# figures = [Circle(2), Square(3)]
# for f in figures:
#     print(f.area())
# shud
#--------------------------------------------------------------------------------------------------------------------



# ЗАДАЧА 7 — Класс Point с магическими методами
# 🇬🇧 English
# Class Point(x, y). Implement __add__, __eq__, __str__
# Example:
# p1 = Point(1, 2)
# p2 = Point(3, 4)
# p3 = p1 + p2
# print(p3)        # Point(4, 6)
# print(p1 == p2)  # False

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         if isinstance(other, Point):
#             return Point(self.x + other.x, self.y + other.y)
        
#     def __eq__(self, other):
#         if isinstance(other, Point):
#             return self.x == other.x and self.y == other.y

#     def __str__(self):
#         return f"Point({self.x}, {self.y})"
# p1 = Point(1, 2)
# p2 = Point(3, 4)
# p3 = p1 + p2
# print(p3)        # Point(4, 6)
# print(p1 == p2)  # False
# shud

#--------------------------------------------------------------------------------------------------------------------


# ЗАДАЧА 8 — Класс User
# 🇷🇺 Русский
# Поля: username, email, role. class переменная user_count. Метод info().
# Classmethod get_total_users(). Staticmethod validate_email(email).
# Пример:
# print(User.validate_email("test@mail.com"))  # True

# class User:
#     user_count = 0

#     def __init__(self, username, email, role):
#         self.username = username
#         self.email = email
#         self.role = role
#         User.user_count += 1

#     def info(self):
#         return f"User: {self.username}, Email: {self.email}, Role: {self.role}"

#     @classmethod
#     def get_total_users(cls):
#         return cls.user_count

#     @staticmethod
#     def validate_email(email):
#         return "@" in email and "." in email.split("@")[-1]
# user1 = User("Amon", "Moshka@example.com", "admin")
# user2 = User("Roma", "Rom@example.com", "user")
# print(user1.info())
# print(user2.info())
# print(User.get_total_users())
# print(User.validate_email("test@mail.com"))  # True
# shud

#--------------------------------------------------------------------------------------------------------------------


# ЗАДАЧА 9 — Абстрактный класс Transport
# 🇷🇺 Русский
# Создай абстрактный класс Transport с методом move(). Подклассы: Car, Bike — реализуют move().
# Пример:
# t = [Car(), Bike()]
# for obj in t:
#     obj.move()



# 🇬🇧 English
# Create abstract class Transport with method move(). Subclasses: Car, Bike implement move().
# Example:
# t = [Car(), Bike()]
# for obj in t:
#     obj.move()

# from abc import ABC, abstractmethod
# class Transport(ABC):
#     @abstractmethod
#     def move(self):
#         pass

# class Car(Transport):
#     def move(self):
#         print("Car is moving")

# class Bike(Transport):
#     def move(self):
#         print("Bike is moving")


# t = [Car(), Bike()]
# for obj in t:
#     obj.move()
# shud

#--------------------------------------------------------------------------------------------------------------------


# ЗАДАЧА 10 — Система Library
# 🇷🇺 Русский
# Классы: Book(title, author), Library (all_books — class переменная), методы add_book(), show_books()
# User(name) — может брать книги методом borrow_book(book). Список книг инкапсулирован.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __str__(self):
        return f"{self.title} by {self.author}"
class Library:
    all_books = []

    @classmethod
    def add_book(cls, book):
        cls.all_books.append(book)

    @classmethod
    def show_books(cls):
        for book in cls.all_books:
            print(book)
class User:
    def __init__(self, name):
        self.name = name
