# 32.  A Ticket class that knows if it's overdue (dataclass). Key idea: @dataclass writes init for you.

from dataclasses import dataclass
from datetime import date


@dataclass
class Ticket:
    id: int
    title: str
    due_date: date
    done: bool = False

    def is_overdue(self, today: date | None = None) -> bool:
        if self.done:
            return False

        current_date = today or date.today()

        # return True if current date is greater than the due date
        return current_date > self.due_date


def main():
    ref_today = date(2026, 12, 20)

    ticket_list = [Ticket(1, "first ticket", date(2026, 11, 30)),
                   Ticket(2, "second ticket", date(2026, 12, 29)),
                   Ticket(3, "third ticket", date(2026, 12, 29), True),
                   Ticket(4, "fourth ticket", date(2026, 11, 30), True),
                   Ticket(5, "fifth ticket", ref_today),
                   Ticket(6, "sixth ticket", ref_today, True)
                ]

    for ticket in ticket_list:
        print(f"Ticket id: {ticket.id} - {ticket.title} is overdue: {ticket.is_overdue()}")

if __name__ == "__main__":
    main()
    