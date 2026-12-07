Вопрос 1. Что выведет этот код?
numbers = [1, 2, 3, 4, 5]

result = [x * 2 for x in numbers if x > 2]

print(result) - [6, 8, 10]

Вопрос 2. Чем отличаются эти две записи?
a = [x * 2 for x in numbers] - список
b = {x * 2 for x in numbers} - множество

Вопрос 3. Что получится?
names = ["Alex", "Maria", "John"]

result = {name: len(name) for name in names if len(name) > 4} - {"Maria": 5}

Вопрос 4. Что выведет код?
numbers = [1, 2, 2, 3, 3, 3]

result = {x for x in numbers}

print(result) - {1, 2, 3}

Вопрос 5. Какой результат будет здесь?
matrix = [
    [1, 2],
    [3, 4]
]

result = [x for row in matrix for x in row]

print(result) - [1, 2, 3, 4]

Вопрос 6. Как думаешь, почему иногда обычный for лучше comprehension? - потому-что обычный for легче читается в некоторых случаях
