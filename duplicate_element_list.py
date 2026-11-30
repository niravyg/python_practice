numbers = [1, 2, 3, 2, 4, 5, 1, 6]

for number in range(len(numbers)):
    next_number = number + 1

    while next_number < len(numbers):
        if numbers[number] == numbers[next_number]:
            del numbers[next_number]
        else:
            next_number += 1

print("List without duplicates:", numbers)