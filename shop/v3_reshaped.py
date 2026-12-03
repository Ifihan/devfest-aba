"""Version 3. Tools merged and reshaped, with schemas that do some of the explaining."""

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field
from genkit import tool

from shop.data import ORDERS, PRODUCTS, order_by_id


class FindProductsInput(BaseModel):
    category: Literal["shoes", "bags", "jackets"] | None = Field(
        default=None, description="Product category. Leave empty to search all categories.")
    color: Literal["black", "white", "brown", "green", "blue", "grey"] | None = Field(
        default=None, description="Colour. Only these colours exist in the store.")
    size: str | None = Field(
        default=None, description="EU shoe size such as '43', or S, M, L or XL for jackets.")
    max_price_usd: float | None = Field(default=None, gt=0, description="Upper price limit in US dollars.")
    name: str | None = Field(default=None, description="Part of the product name, such as 'Trail Runner'.")


class OrderStatusInput(BaseModel):
    order_id: str = Field(pattern=r"^ORD-\d{5}$", description="Order ID in the form ORD-12345.")


class CustomerOrdersInput(BaseModel):
    customer_name: str = Field(description="The customer's full name.")
    placed_after: date | None = Field(default=None, description="Only return orders placed on or after this date.")


async def find_products(inp: FindProductsInput):
    """Find products and return everything about each match in one call: ID, name, colour,
    price in US dollars and stock for every size."""
    out = []
    for p in PRODUCTS:
        if inp.category and p["category"] != inp.category:
            continue
        if inp.color and p["color"] != inp.color:
            continue
        if inp.max_price_usd and p["price"] > inp.max_price_usd:
            continue
        if inp.name and inp.name.lower() not in p["name"].lower():
            continue
        if inp.size and p["stock"].get(inp.size.upper(), p["stock"].get(inp.size, 0)) == 0:
            continue
        out.append(p)
    return out


async def get_order_status(inp: OrderStatusInput):
    """Get an order and its delivery status by order ID: items, date placed, shipping status,
    carrier, tracking number and expected delivery date."""
    return order_by_id(inp.order_id) or "No order with that ID."


async def find_orders_by_customer(inp: CustomerOrdersInput):
    """Find a customer's orders by their name, newest first. Returns each order's ID, date
    placed, items and status."""
    hits = [o for o in ORDERS if o["customer"].lower() == inp.customer_name.strip().lower()
            and (not inp.placed_after or o["placed"] >= str(inp.placed_after))]
    return sorted(hits, key=lambda o: o["placed"], reverse=True) or "No orders found for that name."


TOOLS = [tool(f) for f in (find_products, get_order_status, find_orders_by_customer)]
