"""Version 1. Tools written in a hurry, the way most of them start."""

from pydantic import BaseModel
from genkit import tool

from shop.data import PRODUCTS, order_by_id, product_by_id


class Q(BaseModel):
    q: str


class Id(BaseModel):
    id: str


class Item(BaseModel):
    item: str


class Data(BaseModel):
    data: str


class Info(BaseModel):
    info: str


async def search(inp: Q):
    """Searches."""
    words = inp.q.lower().split()
    hits = [p for p in PRODUCTS if any(w in f"{p['name']} {p['category']} {p['color']}".lower() for w in words)]
    return [{"id": p["id"], "name": p["name"]} for p in hits]


async def lookup(inp: Id):
    """Looks up an item."""
    p = product_by_id(inp.id)
    return {"id": p["id"], "name": p["name"], "category": p["category"], "color": p["color"]} if p else "not found"


async def stock(inp: Item):
    """Gets stock."""
    p = product_by_id(inp.item)
    return p["stock"] if p else "not found"


async def price(inp: Item):
    """Gets price."""
    p = product_by_id(inp.item)
    return p["price"] if p else "not found"


async def order(inp: Data):
    """Order stuff."""
    o = order_by_id(inp.data)
    return {k: o[k] for k in ("id", "customer", "placed", "items")} if o else "not found"


async def delivery(inp: Info):
    """Delivery info."""
    o = order_by_id(inp.info)
    return {k: o[k] for k in ("status", "carrier", "tracking", "eta")} if o else "not found"


TOOLS = [tool(f) for f in (search, lookup, stock, price, order, delivery)]
