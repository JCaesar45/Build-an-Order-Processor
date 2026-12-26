import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
catalog = json.loads((ROOT / "data" / "catalog.json").read_text())
inventory = catalog["inventory"]
discount_codes = catalog["discount_codes"]
lock = threading.Lock()


def place_order(items, code):
    if not isinstance(items, dict) or not items:
        raise ValueError("Your order is empty.")
    for product_id, quantity in items.items():
        if product_id not in inventory:
            raise ValueError(f"Product ID {product_id} is not in the inventory.")
        if type(quantity) is not int or quantity < 1:
            raise ValueError("Quantity must be a positive whole number.")
        available = inventory[product_id]["quantity"]
        if quantity > available:
            raise ValueError(
                f"Insufficient stock for product ID {product_id}: "
                f"requested {quantity}, available {available}."
            )
    if code is not None and (not isinstance(code, str) or code not in discount_codes):
        raise ValueError(f"Invalid discount code: {code}.")

    percent = round(discount_codes.pop(code) * 100) if code else 0
    subtotal = 0
    for product_id, quantity in items.items():
        subtotal += round(inventory[product_id]["price"] * 100) * quantity
        inventory[product_id]["quantity"] -= quantity
    return (subtotal * (100 - percent) + 50) // 100


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body, kind="application/json"):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, data):
        self.reply(status, json.dumps(data).encode())

    def do_GET(self):
        if self.path == "/":
            page = (ROOT / "web" / "index.html").read_bytes()
            self.reply(200, page, "text/html; charset=utf-8")
        elif self.path == "/api/catalog":
            self.send_json(200, {"inventory": inventory})
        else:
            self.send_json(404, {"error": "Not found."})

    def do_POST(self):
        if self.path != "/api/orders":
            return self.send_json(404, {"error": "Not found."})
        if self.headers.get("Content-Type") != "application/json":
            return self.send_json(415, {"error": "Send JSON."})
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 4096:
                raise ValueError("Invalid request size.")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError("Invalid order.")
            with lock:
                total = place_order(data.get("items"), data.get("code"))
        except ValueError as error:
            return self.send_json(400, {"error": str(error)})
        self.send_json(201, {"total_cents": total})


if __name__ == "__main__":
    print("Open http://127.0.0.1:8000")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
