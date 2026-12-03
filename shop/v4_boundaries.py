"""Version 4. The same tools as version 3. Only the descriptions change: each one now says
when not to use it."""

from genkit import tool

from shop.v3_reshaped import find_orders_by_customer, find_products, get_order_status

TOOLS = [
    tool(find_products, description=(
        "Find products this store sells and return everything about each match in one call: "
        "ID, name, colour, price in US dollars and stock for every size. "
        "Not for general questions about shoes, clothing or how to care for them. Answer those yourself.")),
    tool(get_order_status, description=(
        "Get an order and its delivery status by order ID: items, date placed, shipping status, "
        "carrier, tracking number and expected delivery date. "
        "Only use an order ID the customer gave you or one returned by find_orders_by_customer. "
        "Never guess or construct an order ID.")),
    tool(find_orders_by_customer, description=(
        "Find a customer's orders by their name, newest first. Returns each order's ID, date placed, "
        "items and status. Use this when the customer gives their name but not an order ID.")),
]
