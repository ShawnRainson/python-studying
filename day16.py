#Задание 1.
numbers = [5, 10, 15, 20]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
print(next(iterator))

#Задание 2.
word = "PYTHON"
iterator2 = iter(word)
print(next(iterator2))
print(next(iterator2))
print(next(iterator2))
print(next(iterator2))

#Задание 3.
colors = ["red", "green", "blue"]
iterator3 = iter(colors)
print(next(iterator3))
print(next(iterator3))
print(next(iterator3))
#print(next(iterator3))#Exception has occurred: StopIteration
#exception: no description

#Задание 4.
numbers2 = [2, 4, 6, 8, 10]
iterator4 = iter(numbers2)
while True:
    try:
        print(next(iterator4))
    except StopIteration:
        print("StopIteration")
        break

#⭐ Звёздное задание
def consume_iterator(data):
    new_list = []
    iterator = iter(data)

    while True:
        try:
            new_list.append(next(iterator))
        except StopIteration:
            break

    return new_list

print(consume_iterator([10, 20, 30, 40]))
print(consume_iterator("HELLO"))
print(consume_iterator((1, 2, 3)))