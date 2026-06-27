def collect_operational_data():
    return {
        "stock": [
            {"item": "Laptop", "qty": 3, "daily_usage": 1},
            {"item": "Router", "qty": 12, "daily_usage": 2}
        ],
        "deliveries": [
            {"order_id": "BG-102", "delay": 45},
            {"order_id": "BG-103", "delay": 10}
        ],
        "errors": [
            {"code": "E502", "msg": "Timeout server"},
            {"code": "E301", "msg": "API slow"}
        ]
    }
