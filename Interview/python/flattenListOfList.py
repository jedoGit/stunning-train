# 30.  Flatten a list of lists (nested comprehension). Key idea: read it left to right like two for loops.

    # orders = [
    #     {"order_id": "ORD-100", "items": [{"sku": "LAPTOP-1", "qty": 1}]},
    #     {"order_id": "ORD-101", "items": None},  # Cancelled/null payload from API
    #     {"order_id": "ORD-102"},                 # Missing "items" key entirely
    #     {"order_id": "ORD-103", "items": [{"sku": "MOUSE-2", "qty": 2}, {"sku": "CABLE-9", "qty": 1}]},
    # ]

    # role_assignments = [
    #     {"service": "billing", "scopes": ["invoices:read", "refunds:write"]},
    #     {"service": "analytics", "scopes": ["invoices:read", "reports:view"]},
    #     {"service": "guest", "scopes": []},
    # ]

    # raw_logs = [
    #     "2026-12-18 ERROR db-timeout",
    #     "   ",  # Blank whitespace line
    #     "2026-12-18 WARN  cache-miss",
    # ]

def flatten_list_of_orders(records: list[list[dict]], key: str) -> list:
    res = [item for record in records for item in (record.get(key) or [])]
    return res

def flatten_role_assignments(records: list[dict]) -> set[str]:
    res = {scopes for record in records for scopes in record.get("scopes", [])}
    return res

def flatten_raw_logs(raw_logs: list[str]) -> list[str]:
    res = [token for line in raw_logs for token in line.split()]
    return res

def main():
    orders = [
        {"order_id": "ORD-100", "items": [{"sku": "LAPTOP-1", "qty": 1}]},
        {"order_id": "ORD-101", "items": None},  # Cancelled/null payload from API
        {"order_id": "ORD-102"},                 # Missing "items" key entirely
        {"order_id": "ORD-103", "items": [{"sku": "MOUSE-2", "qty": 2}, {"sku": "CABLE-9", "qty": 1}]},
    ]

    role_assignments = [
        {"service": "billing", "scopes": ["invoices:read", "refunds:write"]},
        {"service": "analytics", "scopes": ["invoices:read", "reports:view"]},
        {"service": "guest", "scopes": []},
    ]

    raw_logs = [
            "2026-12-18 ERROR db-timeout",
            "   ",  # Blank whitespace line
            "2026-12-18 WARN  cache-miss",
        ]

    list_of_orders = flatten_list_of_orders(orders, "items")
    print(f"List of Orders: {list_of_orders}")

    list_of_scopes = flatten_role_assignments(role_assignments)
    print(f"Role Assignments: {list_of_scopes}")

    list_of_tokens = flatten_raw_logs(raw_logs)
    print(f"List of Tokens: {list_of_tokens}")    

if __name__ == "__main__":
    main()
