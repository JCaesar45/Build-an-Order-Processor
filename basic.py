def find_order(order_id, order_history):
    for order in order_history:
        if order['order_id'] == order_id:
            return order
    raise ValueError(f'Order ID {order_id} not found in order history.')


def verify_availability(order, inventory):
    for item in order['products']:
        product_id = item['product_id']
        quantity = item['quantity']
        if product_id not in inventory:
            raise ValueError(f'Product ID {product_id} is not in the inventory.')
        available = inventory[product_id]['quantity']
        if quantity > available:
            raise ValueError(
                f'Insufficient stock for product ID {product_id}: '
                f'requested {quantity}, available {available}.'
            )


def get_discount_rate(order, discount_codes):
    code = order['discount_code']
    if code is None:
        return 0.0
    if code not in discount_codes:
        raise ValueError(f'Invalid discount code: {code}.')
    return discount_codes[code]


def process_order(order_id, order_history, inventory, discount_codes):
    try:
        order = find_order(order_id, order_history)
    except ValueError as error:
        print(f'Error processing order {order_id}: {error}')
        return

    try:
        # Run both checks before changing anything
        verify_availability(order, inventory)
        rate = get_discount_rate(order, discount_codes)
    except ValueError as error:
        print(f'Error processing order {order_id}: {error}')
        order['status'] = 'failed'
    else:
        total = 0
        for item in order['products']:
            product = inventory[item['product_id']]
            total += product['price'] * item['quantity']
            product['quantity'] -= item['quantity']
        total = round(total * (1 - rate), 2)
        print(f'Order {order_id} total: ${total}')
        order['status'] = 'processed'
        if order['discount_code'] is not None:
            del discount_codes[order['discount_code']]

    print(f"Order {order_id} processing completed. Current status: {order['status']}")
