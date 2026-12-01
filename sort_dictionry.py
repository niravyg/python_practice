students = {
    "Amit": 75,
    "Rahul": 90,
    "Neha": 85,
    "Priya": 60
}
result = dict(sorted(students.items(), key = lambda item: item[1]))
print("Sorted dictionary by values:", result)