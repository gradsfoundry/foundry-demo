"""Pretend to be customers: place an order every half second, until you press Ctrl+C.

    uv run --with httpx python weeks/week-6-observability/code/traffic.py

Most orders are for real products; now and then one is for a product that
doesn't exist (404), like real customers with an old link.
"""
import random
import time

import httpx

URL = "http://localhost:8000"

print("Placing orders on", URL, "(Ctrl+C to stop)")
while True:
    product = random.choice([1, 1, 2, 3, 99])
    order = {"product_id": product, "quantity": random.randint(1, 3), "card_number": "4111111111111111"}
    try:
        r = httpx.post(f"{URL}/orders", json=order, timeout=10)
        print(r.status_code, r.text[:80])
    except httpx.HTTPError as e:
        print("no answer:", e)
    time.sleep(0.5)
