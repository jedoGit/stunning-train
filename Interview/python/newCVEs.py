
# 11.  List CVEs in this week's Wiz scan that weren't in last week's (set). Key idea: set difference.

# # Scan 1 (e.g., last week's Wiz vulnerability scan)
# wiz_cves_scan1 = [
#     "CVE-2024-3094",
#     "CVE-2023-44487",
#     "CVE-2024-21626",
#     "CVE-2023-38545",
#     "CVE-2024-6387",
#     "CVE-2021-44228",
# ]

# # Scan 2 (e.g., current week's Wiz vulnerability scan)
# wiz_cves_scan2 = [
#     "CVE-2023-44487",
#     "CVE-2024-6387",
#     "CVE-2021-44228",
#     "CVE-2024-45337",
#     "CVE-2025-21587",
#     "CVE-2024-2961",
# ]


# set1 = set(wiz_cves_scan1)
# set2 = set(wiz_cves_scan2)

# # 1. Persistent CVEs (found in BOTH scans)
# common_cves = set1 & set2

# # 2. Newly detected CVEs (in Scan 2, not in Scan 1)
# new_cves = set2 - set1

# # 3. Remediated/resolved CVEs (in Scan 1, gone in Scan 2)
# resolved_cves = set1 - set2

# # 4. All unique CVEs across both scans
# all_cves = set1 | set2

# print("Persistent:", common_cves)
# print("New:", new_cves)
# print("Resolved:", resolved_cves)



def new_cves(last_week: list[str], this_week: list[str]) -> set[str]:
    return sorted(set(this_week) - set(last_week))

def remediated_cves(last_week: list[str], this_week: list[str]) -> set[str]:
    return sorted(set(last_week) - set(this_week))

def persistent_cves(last_week: list[str], this_week: list[str]) -> set[str]:
    return sorted(set(last_week) & set(this_week))

def all_cves(last_week: list[str], this_week: list[str]) -> set[str]:
    return sorted(set(last_week) | set(this_week))

def main():
    # Scan 1 (e.g., last week's Wiz vulnerability scan)
    wiz_cves_scan1 = [
        "CVE-2024-3094",
        "CVE-2023-44487",
        "CVE-2024-21626",
        "CVE-2023-38545",
        "CVE-2024-6387",
        "CVE-2021-44228",
    ]

    # Scan 2 (e.g., current week's Wiz vulnerability scan)
    wiz_cves_scan2 = [
        "CVE-2023-44487",
        "CVE-2024-6387",
        "CVE-2021-44228",
        "CVE-2024-45337",
        "CVE-2025-21587",
        "CVE-2024-2961",
    ]

    print(f"All CVEs: {all_cves(wiz_cves_scan2, wiz_cves_scan1)}")
    print(f"New CVEs: {new_cves(wiz_cves_scan2, wiz_cves_scan1)}")
    print(f"Remediated CVEs: {remediated_cves(wiz_cves_scan2, wiz_cves_scan1)}")
    print(f"Persistent CVEs: {persistent_cves(wiz_cves_scan2, wiz_cves_scan1)}")


if __name__ == "__main__":
    main()