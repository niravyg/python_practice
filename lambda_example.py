numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_number = list(filter(lambda x: x % 2 == 0, numbers))
odd_number = list(filter(lambda x: x % 2 != 0, numbers))
greater_then_five = list(filter(lambda x: x > 5, numbers))
dived_by_two_three = list(filter(lambda x: x %2 == 0 and x % 3 ==0, numbers))

print("Even numbers:", even_number)
print("Odd numbers:", odd_number)
print("Numbers greater than five:", greater_then_five)
print("Numbers divisible by both 2 and 3:", dived_by_two_three)