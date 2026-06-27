def detect_issues(snapshot):
    issues = []

    for s in snapshot.get("stock", []):
        if s["qty"] < 5:
            issues.append({
                "type": "low_stock",
                "item": s["item"],
                "qty": s["qty"],
                "severity": 3
            })

        if s["qty"] < 20 and s["daily_usage"] > 5:
            days_left = s["qty"] // s["daily_usage"]
            issues.append({
                "type": "forecast_low_stock",
                "item": s["item"],
                "days_left": days_left,
                "severity": 2
            })

    for d in snapshot.get("deliveries", []):
        if d["delay"] > 30:
            issues.append({
                "type": "delivery_delay",
                "order_id": d["order_id"],
                "delay": d["delay"],
                "severity": 4
            })

    errors = snapshot.get("errors", [])
    for e in errors:
        issues.append({
            "type": "system_error",
            "code": e["code"],
            "msg": e["msg"],
            "severity": 5
        })

    if len(errors) > 5:
        issues.append({
            "type": "error_spike",
            "count": len(errors),
            "severity": 5
        })

    return issues
