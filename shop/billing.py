def average_order_value(orders):
    """Average total of a list of orders, ignoring cancelled ones. Each order is a dict with a 'total' key."""
    orders = [order for order in orders if order.get("status") != "cancelled"]
    if not orders:
        return 0.0
    total = sum(order["total"] for order in orders)
    return total / len(orders)
