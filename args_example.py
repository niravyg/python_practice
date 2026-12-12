def numeric(*args):
    total = sum(args)
    average = total/len(args)
    largest = max(args)
    
    print(f"Total: {total}")
    print(f"Average: {average}")
    print(f"Largest: {largest}")

numeric(10, 20, 30, 40, 50)