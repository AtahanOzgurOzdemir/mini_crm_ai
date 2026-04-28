def calculate_score(customer):
    return customer.total_spent * 0.7 + customer.purchase_count * 0.3