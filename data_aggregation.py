orders = [
    {"user_id": 1, "amount": 500, "status": "completed"},
    {"user_id": 2, "amount": 300, "status": "pending"},
    {"user_id": 1, "amount": 700, "status": "completed"},
    {"user_id": 3, "amount": 200, "status": "completed"},
    {"user_id": 2, "amount": 400, "status": "completed"}
]

completed_orders = [order for order in orders if order['status'] == 'completed']
total_completed_amount = sum(order['amount'] for order in completed_orders)
total_completed_amount_user = {order['user_id']: 0 for order in completed_orders}
for order in completed_orders:
    total_completed_amount_user[order['user_id']] += order['amount']

spending_more_user = max(orders,key=lambda x: x['amount'])

print("Total amount of completed orders:", total_completed_amount)
print("Total amount of completed orders by user:", total_completed_amount_user)
print("User with the highest spending:", spending_more_user)