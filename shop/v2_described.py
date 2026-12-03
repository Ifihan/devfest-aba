"""Version 2. Same six jobs, with clear names and descriptions."""

from pydantic import BaseModel, Field
from genkit import tool

from shop.data import PRODUCTS, order_by_id, product_by_id


class SearchInput(BaseModel):
    query: str = Field(description="Keywords to search for, such as a product name, category or colour.")


class ProductInput(BaseModel):
    product_id: str = Field(description="The product ID, for example P-101.")


class StockInput(BaseModel):
    product_id: str = Field(description="The product ID, for example P-101.")
    size: str = Field(description="The size to check.")


class OrderInput(BaseModel):
    order_id: str = Field(description="The order ID.")


async def search_catalog(inp: SearchInput):
    """Search the product catalog by keyword. Returns matching product IDs and names only.
    Use get_product, get_stock_level and get_price to get details for a product."""
    words = inp.query.lower().split()
    hits = [p for p in PRODUCTS if any(w in f"{p['name']} {p['category']} {p['color']}".lower() for w in words)]
    return [{"id": p["id"], "name": p["name"]} for p in hits]


async def get_product(inp: ProductInput):
    """Get the name, category and colour of a product by its ID."""
    p = product_by_id(inp.product_id)
    return {"id": p["id"], "name": p["name"], "category": p["category"], "color": p["color"]} if p else "not found"


async def get_stock_level(inp: StockInput):
    """Get how many units of a product are in stock in a given size."""
    p = product_by_id(inp.product_id)
    if not p:
        return "not found"
    return {"product_id": p["id"], "size": inp.size, "in_stock": p["stock"].get(inp.size, 0)}


async def get_price(inp: ProductInput):
    """Get the price of a product in US dollars."""
    p = product_by_id(inp.product_id)
    return {"product_id": p["id"], "price_usd": p["price"]} if p else "not found"


async def get_order(inp: OrderInput):
    """Get an order by its ID. Returns the customer, the date it was placed and the items."""
    o = order_by_id(inp.order_id)
    return {k: o[k] for k in ("id", "customer", "placed", "items")} if o else "not found"


async def get_delivery_status(inp: OrderInput):
    """Get the delivery status of an order: shipping status, carrier, tracking number and expected delivery date."""
    o = order_by_id(inp.order_id)
    return {k: o[k] for k in ("id", "status", "carrier", "tracking", "eta")} if o else "not found"


TOOLS = [tool(f) for f in (search_catalog, get_product, get_stock_level, get_price, get_order, get_delivery_status)]
