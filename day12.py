#Задание 6. Безопасное получение данных
def get_user_info(user, key):
    return user.get(key, "Not found.")

user = {
    "name": "Alex",
    "age": 25
}

print(get_user_info(user, "name"))
print(get_user_info(user, "email"))

#Задание 7. Подсчёт товаров
items = [
    "apple",
    "banana",
    "apple",
    "orange",
    "banana",
    "apple"
]

def count_items(items):
    dict_items = {}
    for item in items:
        if item not in dict_items:
            dict_items[item] = 1
        elif item in dict_items:
            dict_items[item] += 1

    return dict_items

print(count_items(items))# Я не понял где тут нужен get, так что не использовал его

#Задание 8. Работа с пользователями
users = {
    "user_1": {
        "name": "Alex",
        "age": 25
    },
    "user_2": {
        "name": "Maria",
        "age": 30
    }
}

def update_user(users, user_id, key, value):
    if user_id in users.keys():
        users[user_id].update({
            key: value
        })

    return users

print(update_user(users, "user_2", "age", 31))
print(update_user(users, "user_3", "age", 31))

#⭐ Мини-челлендж сенсея
shop = {
    "products": [
        {"name": "Laptop", "price": 1200, "stock": 5},
        {"name": "Phone", "price": 800, "stock": 10},
        {"name": "Monitor", "price": 300, "stock": 0},
        {"name": "Keyboard", "price": 100, "stock": 7}
    ]
}

def analyze_shop(shop):
    analyze_dict = {}
    total_products = len(shop["products"])
    available_products = 0
    out_of_stock = []
    total_value = []
    for stock in shop["products"]:
        if stock["stock"] > 0:
            available_products += 1
        elif stock["stock"] == 0:
            out_of_stock.append(stock["name"])

    for item in shop["products"]:
        prod_value = item["price"] * item["stock"]
        total_value.append(prod_value)

    analyze_dict.update({
        "total_products": total_products,
        "available_products": available_products,
        "out_of_stock": out_of_stock,
        "total_value": sum(total_value) 
    })

    return analyze_dict

print(analyze_shop(shop))
#Я выполнил, но заметил один момент, ты в результате просишь чтобы total_value было 7300
#Я так понял что это общая стоимость всех товаров на складе, но тут не получается 7300
#Либо ты ошибся, либо я что-то не поянл