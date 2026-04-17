import sqlite3

conn1 = sqlite3.connect('animals.db')
cursor1 = conn1.cursor()

cursor1.execute('''CREATE TABLE IF NOT EXISTS dogs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    breed TEXT NOT NULL
)''')

# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
    
#     def info(self):
#         return f"Животное: {self.name}, возраст: {self.age}"

# class Dog(Animal):
#     def __init__(self, name, age, breed):
#         super().__init__(name, age)
#         self.breed = breed
    
#     def info(self):
#         return f"Собака: {self.name}, возраст: {self.age}, порода: {self.breed}"

# dog = Dog("Рекс", 5, "Лабрадор")
# print(f"Создан объект: {dog.info()}")

# cursor1.execute('INSERT INTO dogs (name, age, breed) VALUES (?, ?, ?)',
#                 (dog.name, dog.age, dog.breed))

# cursor1.execute('INSERT INTO dogs (name, age, breed) VALUES (?, ?, ?)',
#                 ("Макс", 3, "Овчарка"))
# cursor1.execute('INSERT INTO dogs (name, age, breed) VALUES (?, ?, ?)',
#                 ("Белка", 2, "Спаниель"))

# conn1.commit()

# print("\nВсе записи из таблицы dogs:")
# cursor1.execute('SELECT * FROM dogs')
# for row in cursor1.fetchall():
#     print(f"  ID: {row[0]}, Имя: {row[1]}, Возраст: {row[2]}, Порода: {row[3]}")

# conn1.close()


conn2 = sqlite3.connect('employees.db')
cursor2 = conn2.cursor()

# cursor2.execute('''CREATE TABLE IF NOT EXISTS programmers (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     salary INTEGER NOT NULL,
#     language TEXT NOT NULL
# )''')

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
    
#     def work(self):
#         return f"{self.name} работает, зарплата: {self.salary}"

# class Programmer(Employee):
#     def __init__(self, name, salary, language):
#         super().__init__(name, salary)
#         self.language = language
    
#     def code(self):
#         return f"{self.name} пишет код на {self.language}"

# programmer = Programmer("Иван", 80000, "Python")
# print(f"Создан объект: {programmer.work()}")
# print(f"Дополнительно: {programmer.code()}")

# cursor2.execute('INSERT INTO programmers (name, salary, language) VALUES (?, ?, ?)',
#                 (programmer.name, programmer.salary, programmer.language))

# cursor2.execute('INSERT INTO programmers (name, salary, language) VALUES (?, ?, ?)',
#                 ("Петр", 75000, "Java"))
# cursor2.execute('INSERT INTO programmers (name, salary, language) VALUES (?, ?, ?)',
#                 ("Мария", 85000, "JavaScript"))

# conn2.commit()

# print("\nВсе записи из таблицы programmers:")
# cursor2.execute('SELECT * FROM programmers')
# for row in cursor2.fetchall():
#     print(f"  ID: {row[0]}, Имя: {row[1]}, Зарплата: {row[2]}, Язык: {row[3]}")

conn2.close()


conn3 = sqlite3.connect('transport.db')
cursor3 = conn3.cursor()

# cursor3.execute('''CREATE TABLE IF NOT EXISTS vehicles (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     brand TEXT NOT NULL,
#     speed INTEGER NOT NULL,
#     type TEXT NOT NULL,
#     extra_info TEXT
# )''')

class Transport:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    
    def show_info(self):
        return f"Транспорт: {self.brand}, скорость: {self.speed} км/ч"

class Car(Transport):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)
        self.doors = doors
    
    def show_info(self):
        return f"Автомобиль: {self.brand}, скорость: {self.speed} км/ч, дверей: {self.doors}"

class Bike(Transport):
    def __init__(self, brand, speed, bike_type):
        super().__init__(brand, speed)
        self.bike_type = bike_type
    
    def show_info(self):
        return f"Велосипед: {self.brand}, скорость: {self.speed} км/ч, тип: {self.bike_type}"

car = Car("Toyota", 180, 4)
print(f"Создан объект: {car.show_info()}")

bike = Bike("Trek", 40, "Горный")
print(f"Создан объект: {bike.show_info()}")

cursor3.execute('INSERT INTO vehicles (brand, speed, type, extra_info) VALUES (?, ?, ?, ?)',
                (car.brand, car.speed, "Car", f"Дверей: {car.doors}"))

cursor3.execute('INSERT INTO vehicles (brand, speed, type, extra_info) VALUES (?, ?, ?, ?)',
                (bike.brand, bike.speed, "Bike", f"Тип: {bike.bike_type}"))

cursor3.execute('INSERT INTO vehicles (brand, speed, type, extra_info) VALUES (?, ?, ?, ?)',
                ("BMW", 200, "Car", "Дверей: 2"))
cursor3.execute('INSERT INTO vehicles (brand, speed, type, extra_info) VALUES (?, ?, ?, ?)',
                ("Giant", 45, "Bike", "Тип: Городской"))

conn3.commit()

print("\nВсе записи из таблицы vehicles:")
cursor3.execute('SELECT * FROM vehicles')
for row in cursor3.fetchall():
    print(f"  ID: {row[0]}, Марка: {row[1]}, Скорость: {row[2]} км/ч, Тип: {row[3]}, Дополнительно: {row[4]}")

conn3.close()
