# 19.  Top k tickets by priority (1 is highest), then oldest first (sorted). Key idea: tuple key, then slice [:k].

# tickets = [
#     {"id": "T-101", "priority": 2, "created_at": "2026-12-07T08:00:00Z"},
#     {"id": "T-102", "priority": 1, "created_at": "2026-12-07T09:15:00Z"},
#     {"id": "T-103", "priority": 3, "created_at": "2026-12-07T07:00:00Z"},
#     {"id": "T-104", "priority": 1, "created_at": "2026-12-07T08:30:00Z"},
#     {"id": "T-105", "priority": 2, "created_at": "2026-12-07T07:45:00Z"},
# ]

# # k = 3
# expected = [
#     {"id": "T-104", "priority": 1, "created_at": "2026-12-07T08:30:00Z"}, # P1, older
#     {"id": "T-102", "priority": 1, "created_at": "2026-12-07T09:15:00Z"}, # P1, newer
#     {"id": "T-105", "priority": 2, "created_at": "2026-12-07T07:45:00Z"}, # P2, oldest P2
# ]

def top_tickets(tickets: list[dict[str, str | int]], k: int) -> list[dict[str, str | int]]:
    sorted_values = sorted(tickets, key=lambda t: (t["priority"], t["created_at"]))
    top_k_sorted_values = sorted_values[:k]
    return top_k_sorted_values

def main():
    tickets = [
        {"id": "T-101", "priority": 2, "created_at": "2026-12-07T08:00:00Z"},
        {"id": "T-102", "priority": 1, "created_at": "2026-12-07T09:15:00Z"},
        {"id": "T-103", "priority": 3, "created_at": "2026-12-07T07:00:00Z"},
        {"id": "T-104", "priority": 1, "created_at": "2026-12-07T08:30:00Z"},
        {"id": "T-105", "priority": 2, "created_at": "2026-12-07T07:45:00Z"},
    ]

    k = 3
    expected = [
        {"id": "T-104", "priority": 1, "created_at": "2026-12-07T08:30:00Z"}, # P1, older
        {"id": "T-102", "priority": 1, "created_at": "2026-12-07T09:15:00Z"}, # P1, newer
        {"id": "T-105", "priority": 2, "created_at": "2026-12-07T07:45:00Z"}, # P2, oldest P2
    ]

    result = top_tickets(tickets, k)

    for index, ticket in enumerate(result):
        print(f"Sorted Ticket: {ticket}, Test Result: {"PASS" if ticket == expected[index] else "FAIL"}")


if __name__ == "__main__":
    main()