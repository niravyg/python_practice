employees = [
    {"name": "Amit", "salary": 25000, "department": "IT"},
    {"name": "Rahul", "salary": 35000, "department": "HR"},
    {"name": "Neha", "salary": 45000, "department": "IT"},
    {"name": "Priya", "salary": 30000, "department": "HR"},
    {"name": "Jay", "salary": 50000, "department": "IT"}
]

# employee working in It department
it_employees = [emp for emp in employees if emp["department"] == "IT"]
print("Employees in IT department:", it_employees)

# emmployee with highest salary
highest_salary_employee = max(employees, key=lambda emp: emp["salary"])
print("Employee with highest salary:", highest_salary_employee)

# calculate average salary of all employees
average_salary = sum(emp["salary"] for emp in employees) / len(employees)
print("Average salary of all employees:", average_salary)

# Find employees earning more than ₹30,000.
high_earing_employees = [emp for emp in employees if emp['salary'] > 30000]
print("Employees earning more than ₹30,000:", high_earing_employees)

# Count employees in each department.
department_count = {dept : len([emp for emp in employees if emp['department'] == dept]) for dept in set(emp['department'] for emp in employees)}
print("Count of employees in each department:", department_count)