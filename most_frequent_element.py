numbers = [1, 2, 3, 2, 4, 2, 5, 3]
dict1 = dict.fromkeys(numbers)
for key in dict1:
    dict1[key] = numbers.count(key)
frequency = max(dict1, key=dict1.get)

print("Most frequent element:", frequency)