#Задача 1 — удвоение чисел
numbers = [2, 5, 8, 10, 3]
doubled = [num * 2 for num in numbers]
print(doubled)

#Задача 2 — фильтрация
numbers2 = [1, 4, 7, 10, 13, 16, 19, 22]
even_numbers = [num for num in numbers2 if num % 2 == 0]
print(even_numbers)

#Задача 3 — словарь пользователей
users = ["Alex", "Maria", "John", "Anna"]
users_lengths = {name: len(name) for name in users}
print(users_lengths)

#Задача 4 — уникальные квадраты
numbers3 = [2, 2, 3, 3, 4, 4, 5]
squares = {num ** 2 for num in numbers3}
print(squares)

#Задача 5 — преобразование с условием
numbers4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = [num ** 2 for num in numbers4 if num % 2 != 0]
print(result)

#⭐ Звёздный челлендж — анализ магазина
products = {
    "Laptop": 1200,
    "Phone": 800,
    "Mouse": 25,
    "Keyboard": 100,
    "Monitor": 300,
    "Tablet": 450
}

def analyze_products(products):
    return {
        "expensive": {name: price for name, price in products.items() if price > 400},
        "cheap": {name: price for name, price in products.items() if price < 200},
        "product_names": {name for name in products.keys()},
        "price_with_tax": {name: price * 1.21 for name,price in products.items()}
    }

analyzed_products = analyze_products(products)
print(analyzed_products)