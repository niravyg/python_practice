numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# store even number in even list 
even_list = [ i for i in numbers if i%2==0]

# store odd number in odd list
odd_list = [i for i in numbers if i%2!=0]

# sum of even numbers
even_sum = 0

# sum of odd numbers
odd_sum = 0

# Find sum of even
for even in even_list:
    even_sum = even_sum + even

# Find sum of odd
for odd in odd_list:
    odd_sum = odd_sum + odd

# print even sum
print(f"Even Sum: {even_sum}")
#print odd sum
print(f"Odd Sum: {odd_sum}")