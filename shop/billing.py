def average_order_value(orders):
    """Average total of a list of orders. Each order is a dict with a 'total' key."""
    if not orders:
        return 0.0
    total = sum(order["total"] for order in orders)
    return total / len(orders)
