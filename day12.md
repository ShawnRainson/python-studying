Вопрос 1. get()
user = {"name": "Alex"}

print(user.get("age")) - None
print(user.get("age", 18) - 18
print(user) - {"name" : "Alex"}

Вопрос 2. setdefault()
data = {"score": 100}

x = data.setdefault("score", 0)
y = data.setdefault("level", 1)

print(x) - 100
print(y) - 1 
print(data) - {"score": 100, "level": 1}

Вопрос 3. items()
prices = {
    "apple": 2,
    "banana": 3,
    "orange": 4
}

for key, value in prices.items():
    print(key, value * 2)

Результат: {"apple": 4, "banana": 6, "orange": 8}

Вопрос 4. update()
user = {
    "name": "Alex",
    "age": 25
}

user.update({
    "age": 30,
    "city": "Vilnius"
})

print(user) - {"name": "Alex", "age": 30, "city": "Vlinius"}, изменился возраст и добавился город

Вопрос 5. Вложенные словари
company = {
    "employee_1": {
        "name": "John",
        "salary": 2000
    },
    "employee_2": {
        "name": "Anna",
        "salary": 2500
    }
}

company["employee_1"]["salary"] += 500

print(company["employee_1"]["salary"]) - 500
print(company["employee_2"]["salary"]) - 2500