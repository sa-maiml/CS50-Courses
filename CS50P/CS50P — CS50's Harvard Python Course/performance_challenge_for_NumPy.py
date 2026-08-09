import random

list_scores = [random.randint(1, 100) for _ in range(20)]
print(list_scores)

value = 0
for n in list_scores:
    value = value + n

average = value / 20
print(average)

high_performers = list()

for number in list_scores:
    if number > average:
        high_performers.append(number)

for i in high_performers:
    new_value = i * 1.10
    round(new_value, 2)
print(high_performers)
