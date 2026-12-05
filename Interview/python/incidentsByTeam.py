# 15.  Count incidents per team per severity (defaultdict). Key idea: a defaultdict of defaultdicts.

# Sample input:
# incidents = [
#     {"id": 101, "team": "Platform", "severity": "High"},
#     {"id": 102, "team": "Backend", "severity": "Low"},
#     {"id": 103, "team": "Platform", "severity": "Critical"},
#     {"id": 104, "team": "Frontend", "severity": "Medium"},
#     {"id": 105, "team": "Backend", "severity": "High"},
#     {"id": 106, "team": "Platform", "severity": "High"},
# ]

from collections import defaultdict

def incidents_by_team(incidents: list[dict[str, int | str]]) -> dict[str, dict[str, int]]:
    table = defaultdict(lambda: defaultdict(int))
    # what we want to see is:
    # { "team_name": { "High" : count, "Low": count, "Critical": count} }
    for incident in incidents:
        team = incident.get("team", "Unassigned")
        severity = incident.get("severity", "Unknown")
        # Increment the count
        table[team][severity] += 1

    # Convert nested defaultdicts into standard dicts before returning
    # it should look like this: { "team_name": { "High" : count, "Low": count, "Critical": count} }
    return {team: dict(severity) for team, severity in table.items()}

def main():

    incidents = [
        {"id": 101, "team": "Platform", "severity": "High"},
        {"id": 102, "team": "Backend", "severity": "Low"},
        {"id": 103, "team": "Platform", "severity": "Critical"},
        {"id": 104, "team": "Frontend", "severity": "Medium"},
        {"id": 105, "team": "Backend", "severity": "High"},
        {"id": 106, "team": "Platform", "severity": "High"},
    ]

    res = incidents_by_team(incidents)

    print(f"Incidents log: {incidents}")
    print(f"Incidents by team: {res}")


if __name__ == "__main__":
    main()