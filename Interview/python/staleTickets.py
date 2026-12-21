# IDs of tickets open longer than 30 days (datetime). Key idea: date.fromisoformat, then subtract dates to get days.

    # tickets = [
    #     # 1. Open for 31 days -> Included (strictly > 30)
    #     {"id": "T-101", "created_at": "2026-11-20", "status": "open"},
        
    #     # 2. Open for exactly 30 days -> Excluded (boundary test)
    #     {"id": "T-102", "created_at": "2026-11-21", "status": "open"},
        
    #     # 3. Open for 10 days -> Excluded (too recent)
    #     {"id": "T-103", "created_at": "2026-12-11", "status": "open"},
        
    #     # 4. Created 60 days ago, but status is closed -> Excluded
    #     {"id": "T-104", "created_at": "2026-10-22", "status": "closed"},
        
    #     # 5. Open across a year boundary (e.g., 365+ days) -> Included
    #     {"id": "T-105", "created_at": "2025-12-01", "status": "open"},
    # ]

from datetime import date

def stale_tickets(tickets: list[dict[str, str]], today: date | None = None, days: int = 30) -> list[dict[str, str]]:
    current_date = today or date.today()
    stale = [t['id'] for t in tickets
           if (current_date - date.fromisoformat(t['created_at'])).days > days and t['status'].lower() == "open"
           ]
    return stale

def main():

    tickets = [
        # 1. Open for 31 days -> Included (strictly > 30)
        {"id": "T-101", "created_at": "2026-11-20", "status": "open"},
        
        # 2. Open for exactly 30 days -> Excluded (boundary test)
        {"id": "T-102", "created_at": "2026-11-21", "status": "open"},
        
        # 3. Open for 10 days -> Excluded (too recent)
        {"id": "T-103", "created_at": "2026-12-11", "status": "open"},
        
        # 4. Created 60 days ago, but status is closed -> Excluded
        {"id": "T-104", "created_at": "2026-10-22", "status": "closed"},
        
        # 5. Open across a year boundary (e.g., 365+ days) -> Included
        {"id": "T-105", "created_at": "2025-12-01", "status": "open"},
    ]

    stale = stale_tickets(tickets, date.today())
    print(f"Stale Tickets: {stale}")

if __name__ == "__main__":
    main()