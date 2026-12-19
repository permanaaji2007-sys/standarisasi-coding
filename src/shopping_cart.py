"""Modul ShoppingCart: keranjang belanja dengan diskon dan pajak."""

import math


class ShoppingCart:
    """Keranjang belanja sederhana."""

    def __init__(self):
        self.items = []

    def add_item(self, item):
        if not item or not item.get("name") or item.get("price") is None:
            raise ValueError("Invalid item")
        if item["price"] < 0:
            raise ValueError("Price cannot be negative")
        quantity = item.get("quantity") or 1
        existing = next((i for i in self.items if i["name"] == item["name"]), None)
        if existing:
            existing["quantity"] += quantity
        else:
            self.items.append({**item, "quantity": quantity})

    def remove_item(self, name):
        index = next((i for i, it in enumerate(self.items) if it["name"] == name), -1)
        if index == -1:
            raise ValueError("Item not found")
        self.items.pop(index)

    def calculate_subtotal(self):
        return sum(item["price"] * item["quantity"] for item in self.items)

    def calculate_total(self, discount_rate=0, tax_rate=0):
        if discount_rate < 0 or discount_rate > 1:
            raise ValueError("Invalid discount rate")
        if tax_rate < 0 or tax_rate > 1:
            raise ValueError("Invalid tax rate")
        after_discount = self.calculate_subtotal() * (1 - discount_rate)
        # Pembulatan setengah-ke-atas (sama dengan Math.round di JavaScript)
        return math.floor(after_discount * (1 + tax_rate) + 0.5)

    def get_item_count(self):
        return sum(item["quantity"] for item in self.items)

    def clear(self):
        self.items = []
