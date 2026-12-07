#Задание 7. Общие друзья
friends_alex = {"John", "Anna", "Mike", "David"}
friends_maria = {"Anna", "Mike", "Sarah", "Kate"}

def common_friends(friends1, friends2):
    result = friends1 & friends2
    return result

print(common_friends(friends_alex, friends_maria))

#Задание 8. Уникальные посетители
day_1 = ["Alex", "Maria", "John", "Alex"]
day_2 = ["Maria", "David", "John", "Kate"]

def unique_visitors(day1, day2):
    result = set(day1).union(set(day2))
    return result

print(unique_visitors(day_1, day_2))

#Задание 9. Разделение пользователей
registered = {"Alex", "Maria", "John", "David"}
active = {"Maria", "David", "Kate"}

def analyze_users(registered, active):
    result = {
        "active_registered": registered & active,
        "inactive": registered - active,
        "not_registered": active - registered
    }

    return result

print(analyze_users(registered, active))

#Задание 10. Координаты
points = [
    (10, 20),
    (30, 40),
    (10, 20),
    (50, 60)
]

def unique_points(points):
    result = set()
    for i in points:
        result.add(i)

    return result

print(unique_points(points))

#⭐ Мини-челлендж сенсея — анализ подписок
subscriptions = {
    "Alex": {"Python", "Gaming", "Music"},
    "Maria": {"Python", "Design", "Music"},
    "John": {"Gaming", "Music"},
    "Anna": {"Python", "Design"}
}

def analyze_subscriptions(subscriptions):
    alex_unique = subscriptions["Alex"] - subscriptions["Maria"]
    common_alex_maria = subscriptions["Alex"] & subscriptions["Maria"]
    all_categories = subscriptions["Alex"].union(subscriptions["Maria"], subscriptions["John"], subscriptions["Anna"])
    popular_categories = set()

    for i in all_categories:
        counter = 0
        for j in subscriptions.values():
            if i in j:
                counter += 1
                if counter >= 2:
                    popular_categories.add(i)

    result = {
        "all_categories": all_categories,
        "popular_categories": popular_categories,
        "alex_unique": alex_unique,
        "common_alex_maria": common_alex_maria
    }

    return result

print(analyze_subscriptions(subscriptions))
