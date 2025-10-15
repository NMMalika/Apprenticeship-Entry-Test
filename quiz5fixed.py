numbers = [1, 2, 3, 4, 5]
for i in numbers[:]:  # iterate over a copy
    if i % 2 == 0:
        numbers.remove(i)
print(numbers)
