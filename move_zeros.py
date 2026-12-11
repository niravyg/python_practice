numbers = [0, 1, 0, 3, 12]
zero = []

for number in numbers:
    if number == 0:
        zero.append(number)
        numbers.remove(number)
numbers.extend(zero)

print(numbers)