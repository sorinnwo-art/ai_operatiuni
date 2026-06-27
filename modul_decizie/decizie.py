def decide(issues):
    actions = []

    issues = sorted(issues, key=lambda x: x["severity"], reverse=True)

    for issue in issues:
        if issue["type"] == "low_stock":
            actions.append(f"Comandă urgent stoc pentru {issue['item']} (qty={issue['qty']})")

        elif issue["type"] == "forecast_low_stock":
            actions.append(f"Previziune: {issue['item']} va rămâne fără stoc în {issue['days_left']} zile.")

        elif issue["type"] == "delivery_delay":
            actions.append(f"Notifică clientul: întârziere la comanda {issue['order_id']}")

        elif issue["type"] == "system_error":
            actions.append(f"Alertă tehnică: {issue['code']} - {issue['msg']}")

        elif issue["type"] == "error_spike":
            actions.append(f"Spike de erori: {issue['count']} erori detectate!")

    return actions
