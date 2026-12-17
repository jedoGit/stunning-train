# 29.  Find the oldest open ticket (min with key). Key idea: filter first, then min(key=...); handle an empty list.

# tickets = [
#         {
#             "id": "JIRA-101",
#             "status": "closed",
#             "created_at": datetime(2026, 11, 1, 8, 0, tzinfo=timezone.utc),  # Oldest overall, but closed
#         },
#         {
#             "id": "JIRA-104",
#             "status": "open",
#             "created_at": datetime(2026, 12, 15, 14, 30, tzinfo=timezone.utc),
#         },
#         {
#             "id": "JIRA-102",
#             "status": "open",
#             "created_at": datetime(2026, 12, 10, 9, 15, tzinfo=timezone.utc),  # Expected winner
#         },
#         {
#             "id": "JIRA-103",
#             "status": "in_progress",
#             "created_at": datetime(2026, 12, 5, 11, 0, tzinfo=timezone.utc),  # Not "open"
#         },
#     ]

    # tickets = [
    #     {"id": "ZD-40", "status": "OPEN", "created_at": "2026-12-17T05:10:00Z"},
    #     {"id": "ZD-38", "status": "Open", "created_at": "2026-12-16T22:45:00Z"},
    # ]

import datetime
from typing import Any

def open_ones(tickets: list[dict[str, Any]]) -> dict[str, Any] | None:
    # Find the open tickets first. Use list comprehension to build it
    open_tickets = [t 
                    for t in tickets 
                    if t["status"].lower() == "open"
                    ]

    # Look at the open tickets by "created_at" and find the min date
    open_oldest_ticket = min(open_tickets, 
                             key=lambda t: (t["created_at"], t.get("id", "")), 
                             default=None
                             )

    return open_oldest_ticket

def main():
    shared_time = datetime.datetime(2026, 12, 16, 3, 0, tzinfo=datetime.timezone.utc)

    tickets_list = [
        # Happy Path
        [
            {
                "id": "JIRA-101",
                "status": "closed",
                "created_at": datetime.datetime(2026, 11, 1, 8, 0, tzinfo=datetime.timezone.utc),  # Oldest overall, but closed
            },
            {
                "id": "JIRA-104",
                "status": "open",
                "created_at": datetime.datetime(2026, 12, 15, 14, 30, tzinfo=datetime.timezone.utc),
            },
            {
                "id": "JIRA-102",
                "status": "open",
                "created_at": datetime.datetime(2026, 12, 10, 9, 15, tzinfo=datetime.timezone.utc),  # Expected winner
            },
            {
                "id": "JIRA-103",
                "status": "in_progress",
                "created_at": datetime.datetime(2026, 12, 5, 11, 0, tzinfo=datetime.timezone.utc),  # Not "open"
            },
        ],
        # Edgecase: ISO-8601 strings and uppercase status values
        [
            {"id": "ZD-40", "status": "OPEN", "created_at": "2026-12-17T05:10:00Z"},
            {"id": "ZD-38", "status": "Open", "created_at": "2026-12-16T22:45:00Z"},
        ],
        # Edgecase: Shared time
        [
            {"id": "INC-902", "status": "open", "created_at": shared_time},
            {"id": "INC-901", "status": "open", "created_at": shared_time},
        ],
        # Edgecase: None open
        [
            {"id": "INC-501", "status": "closed", "created_at": datetime.datetime(2026, 12, 1)},
            {"id": "INC-502", "status": "resolved", "created_at": datetime.datetime(2026, 12, 2)},
        ]
    ]

    for tickets in tickets_list:
        result = open_ones(tickets)
        print(f"Oldest Open Ticket: {result}")


if __name__ == "__main__":
    main()

    
