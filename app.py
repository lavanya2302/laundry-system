from flask import Flask, request, jsonify
import uuid
from datetime import datetime

app = Flask(__name__)

orders = []

prices = {
    "shirt": 20,
    "pants": 25,
    "saree": 50
}

# -----------------------------
# Home Route
# -----------------------------
@app.route("/")
def home():
    return "<h1>Laundry API Running </h1>"


# -----------------------------
# Create Order (POST)
# -----------------------------
@app.route("/orders", methods=["POST"])
def create_order():
    data = request.json

    if not data:
        return jsonify({"error": "No data provided"}), 400

    customer_name = data.get("customerName")
    phone = data.get("phone")
    items = data.get("items")

    if not customer_name or not phone or not items:
        return jsonify({"error": "Missing fields"}), 400

    total = 0

    for item in items:
        price = prices.get(item.get("type"), 0)
        quantity = item.get("quantity", 0)
        total += price * quantity

    order = {
        "id": str(uuid.uuid4()),
        "customerName": customer_name,
        "phone": phone,
        "items": items,
        "total": total,
        "status": "RECEIVED",
        "createdAt": datetime.now().isoformat()
    }

    orders.append(order)

    return jsonify(order)


# -----------------------------
# View Orders (GET + Filters)
# -----------------------------
@app.route("/orders", methods=["GET"])
def get_orders():
    status = request.args.get("status")
    search = request.args.get("search")

    result = orders

    if status:
        result = [o for o in result if o["status"] == status]

    if search:
        result = [
            o for o in result
            if search.lower() in o["customerName"].lower()
            or search in o["phone"]
        ]

    return jsonify(result)


# -----------------------------
# Update Order Status (PUT)
# -----------------------------
@app.route("/orders/<order_id>/status", methods=["PUT"])
def update_status(order_id):
    data = request.json

    if not data:
        return jsonify({"error": "No data provided"}), 400

    new_status = data.get("status")

    valid_status = ["RECEIVED", "PROCESSING", "READY", "DELIVERED"]

    if new_status not in valid_status:
        return jsonify({"error": "Invalid status"}), 400

    for order in orders:
        if order["id"] == order_id:
            order["status"] = new_status
            return jsonify(order)

    return jsonify({"message": "Order not found"}), 404


# -----------------------------
# Dashboard (GET)
# -----------------------------
@app.route("/dashboard", methods=["GET"])
def dashboard():
    total_orders = len(orders)
    total_revenue = sum(o["total"] for o in orders)

    status_count = {}

    for o in orders:
        status = o["status"]
        status_count[status] = status_count.get(status, 0) + 1

    return jsonify({
        "totalOrders": total_orders,
        "totalRevenue": total_revenue,
        "ordersPerStatus": status_count
    })


# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)