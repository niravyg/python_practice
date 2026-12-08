numbers = [1, 2, 3, 4, 5]

# number of steps to rotate
k = 2

def rotate_list(numbers, k):
    n = len(numbers)
    
    if n == 0:
        return numbers
    
    k = k % n  
    
    rotate_list = numbers[-k:] + numbers[:-k]
    return rotate_list

print("The rotated list is:", rotate_list(numbers, k))
    