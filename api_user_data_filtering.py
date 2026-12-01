users = [
    {"id": 1, "name": "Nirav", "age": 23, "is_active": True},
    {"id": 2, "name": "Amit", "age": 25, "is_active": False},
    {"id": 3, "name": "Rahul", "age": 21, "is_active": True},
    {"id": 4, "name": "Neha", "age": 27, "is_active": True},
    {"id": 5, "name": "Jay", "age": 19, "is_active": False}
]

# Find all active users.
is_active_user = [user for user in users if user['is_active'] == True]
print("Active users:", is_active_user)

#Find active users whose age is greater than 22.
active_users_above_22 = [user for user in users if user['is_active'] == True and user['age'] > 22]
print("Active users above 22:", active_users_above_22)

# Return only their names.
active_user_names = [user['name'] for user in users if user['is_active'] == True]
print("Names of active users:", active_user_names)

#Find the average age of active users.
average_age_active_users = sum(user['age'] for user in users if user['is_active']== True) / len([user for user in users if user['is_active'] == True])
print("Average age of active users:", average_age_active_users)

# Create a dictionary containing user IDs as keys and names as values.
user_id_name_dict = {user['id']: user['name'] for user in users}
print("User ID to Name mapping:", user_id_name_dict)
