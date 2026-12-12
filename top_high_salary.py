employees = [
    {"name": "Amit", "salary": 25000},
    {"name": "Rahul", "salary": 45000},
    {"name": "Neha", "salary": 35000},
    {"name": "Jay", "salary": 50000},
    {"name": "Priya", "salary": 45000}
]

def get_top_three_high_salary(employees):
    
    salaries = []
    for employee in employees:
        salary = employee["salary"]
        
        if salary not in salaries:
            salaries.append(salary)
            
    salaries =sorted(salaries, reverse=True)
    return salaries[:3]

print(get_top_three_high_salary(employees))
    
    