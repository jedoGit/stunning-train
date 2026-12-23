# Total hours per person from CSV text (csv). Key idea: csv.DictReader gives each row as a dict.

#     csv_quoted_commas = '''name,hours,notes
# "Smith, Jane",4.5,"Client call, follow-up"
# "Doe, John",3.0,"Bug fix, issue #42"
# "Smith, Jane",2.5,"Deployment"
# '''

#     csv_messy_names = """name,hours
# alice johnson,4.0
# ALICE   JOHNSON,3.5
# Alice Johnson,1.0
# """

#     csv_dirty_values = """name,hours
# Bob,5.0
# Bob,
# Bob,PTO
# Bob,N/A
# ,4.0
#    ,  
# """

#     csv_reordered_cols = """date,department,hours,name
# 2026-12-01,Engineering,4.5,Dana
# 2026-12-02,Engineering,3.5,Dana
# """

import csv
import io
from typing import Counter

def hours_by_person(csv_text: str) -> dict[str, float]:
    totals = Counter()
    # Reader will be a dict[str, Any]. The keys are the column names
    reader = csv.DictReader(io.StringIO(csv_text.strip()))

    for row in reader:
        name = row["name"].strip()
        hours = float(row["hours"])
        totals[name] += hours

    # totals is a counter() and let's return it as a dict
    return dict(totals)

def main():
    csv_standard = """
            name,hours,task
            Alice,4.5,Coding
            Bob,3.0,Testing
            Alice,2.5,Review
            Charlie,8,Design
            Bob,1.5,Meeting
            """

    res = hours_by_person(csv_standard)

    print(f"Hours by person: {res}")

if __name__ == "__main__":
    main()