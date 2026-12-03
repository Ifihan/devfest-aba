"""Fake store data. Everything the tools read comes from here."""

from datetime import date, timedelta

TODAY = date.today()

PRODUCTS = [
    {"id": "P-101", "name": "Trail Runner", "category": "shoes", "color": "black", "price": 89.0,
     "stock": {"41": 4, "42": 0, "43": 3, "44": 1}},
    {"id": "P-102", "name": "Trail Runner", "category": "shoes", "color": "white", "price": 89.0,
     "stock": {"41": 2, "42": 5, "43": 0, "44": 2}},
    {"id": "P-103", "name": "City Sneaker", "category": "shoes", "color": "white", "price": 65.0,
     "stock": {"40": 3, "41": 6, "42": 4, "43": 2}},
    {"id": "P-104", "name": "Leather Boot", "category": "shoes", "color": "brown", "price": 120.0,
     "stock": {"42": 2, "43": 1, "44": 0}},
    {"id": "P-105", "name": "Canvas Backpack", "category": "bags", "color": "green", "price": 55.0,
     "stock": {"one size": 12}},
    {"id": "P-106", "name": "Rain Jacket", "category": "jackets", "color": "blue", "price": 75.0,
     "stock": {"S": 2, "M": 4, "L": 0, "XL": 1}},
    {"id": "P-107", "name": "Puffer Jacket", "category": "jackets", "color": "black", "price": 110.0,
     "stock": {"M": 3, "L": 2}},
    {"id": "P-108", "name": "Denim Jacket", "category": "jackets", "color": "blue", "price": 68.0,
     "stock": {"S": 1, "M": 0, "L": 3}},
    {"id": "P-109", "name": "Fleece Jacket", "category": "jackets", "color": "grey", "price": 45.0,
     "stock": {"S": 5, "M": 5, "L": 4}},
]

ORDERS = [
    {"id": "ORD-20417", "customer": "Alex Moreno", "placed": str(TODAY - timedelta(days=3)),
     "items": ["P-103 City Sneaker, white, size 42"], "status": "out for delivery",
     "carrier": "SwiftPost", "tracking": "SP-88213", "eta": str(TODAY)},
    {"id": "ORD-20533", "customer": "Jane Doe", "placed": str(TODAY - timedelta(days=6)),
     "items": ["P-105 Canvas Backpack, green"], "status": "shipped",
     "carrier": "SwiftPost", "tracking": "SP-90145", "eta": str(TODAY + timedelta(days=2))},
    {"id": "ORD-19980", "customer": "Jane Doe", "placed": str(TODAY - timedelta(days=40)),
     "items": ["P-109 Fleece Jacket, grey, size M"], "status": "delivered",
     "carrier": "SwiftPost", "tracking": "SP-71002", "eta": str(TODAY - timedelta(days=35))},
]


def product_by_id(product_id: str):
    return next((p for p in PRODUCTS if p["id"].lower() == product_id.strip().lower()), None)


def order_by_id(order_id: str):
    return next((o for o in ORDERS if o["id"].lower() == order_id.strip().lower()), None)
