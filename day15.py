#Задание 1. Есть список:
numbers = [2, 4, 6, 8]
result = map(lambda x: x ** 2, numbers)
print(list(result))

#Задание 2. Есть список:
numbers2 = [3, 8, 11, 14, 17, 20]
result2 = filter(lambda x: x > 10, numbers2)
print(list(result2))

#Задание 3. Есть список:
names = ["Alexander", "Max", "Maria", "John", "Elizabeth"]
result3 = sorted(names, key=lambda name: len(name))
print(result3)

#Задание 4. Есть словарь:
products = {
    "Laptop": 1200,
    "Phone": 800,
    "Mouse": 25,
    "Keyboard": 100
}

result4 = sorted(products.items(), key=lambda item: item[1])
print(result4)

#⭐ Звёздное задание
numbers5 = [15, 3, 22, 8, 11, 4, 19]

def analyze_numbers(numbers):
    return {
        "squares": list(map(lambda x: x ** 2, numbers)),
        "big_numbers": list(filter(lambda x: x > 10, numbers)),
        "sorted_numbers": sorted(numbers)
    }

result5 = analyze_numbers(numbers5)
print(result5)