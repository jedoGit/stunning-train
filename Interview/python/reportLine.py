# 25.  Print an aligned report line: service, passed/total, percent (f-strings). Key idea: format specs like :<12 and :6.1f.

# # 1. Standard Multi-Row Report
# records = [
#     ("auth", 45, 50),
#     ("payments", 99, 100),
#     ("search", 1, 3),
#     ("billing", 0, 25),
#     ("checkout", 120, 120),
# ]

# expected = "\n".join([
#     "auth           45/50   90.0%",
#     "payments      99/100   99.0%",
#     "search           1/3   33.3%",
#     "billing         0/25    0.0%",
#     "checkout     120/120  100.0%",
# ])

# # 2. Edge Cases: Zero Total & Long Service Name
# edge_records = [
#     ("analytics", 0, 0),
#     ("notifications", 10, 10),
# ]

# expected_edge = "\n".join([
#     "analytics        0/0    0.0%",
#     "notifications   10/10  100.0%",
# ])

# # 3. Empty List Input
# assert format_report([]) == ""

def report_line(records: list[tuple[str, int, int]]) -> str:
    result: list[str] = []
    for service, passed, total in records:
        percent = ((passed / total)  * 100) if total > 0 else 0.0
        ratio = f"{passed}/{total}"
        result.append(f"{service:<12}{ratio:>7}{percent:6.1f}%")
    return "\n".join(result)

def main():
    records = [
        ("auth", 45, 50),
        ("payments", 99, 100),
        ("search", 1, 3),
        ("billing", 0, 25),
        ("checkout", 120, 120),
    ]

    expected_1 = "\n".join([
        "auth          45/50  90.0%",
        "payments     99/100  99.0%",
        "search          1/3  33.3%",
        "billing        0/25   0.0%",
        "checkout    120/120 100.0%"
    ])

    result_1 = report_line(records)
    print(f"Expected 1: \n{expected_1}")
    print(f"\nResult 1: \n{result_1}\n\nStatus: {"PASS" if result_1 == expected_1 else "FAIL"}\n")
    print(f"{"="*20}\n")

    edge_records = [
        ("analytics", 0, 0),
        ("notifications", 10, 10),
    ]

    expected_edge = "\n".join([
        "analytics       0/0   0.0%",
        "notifications  10/10 100.0%"
    ])

    result_2 = report_line(edge_records)
    print(f"Expected Edge: \n{expected_edge}")
    print(f"\nResult Edge: \n{result_2}\n\nStatus: {"PASS" if result_2 == expected_edge else "FAIL"}\n")
    print(f"{"="*20}\n")

    empty_record = []
    expected_empty = ""

    result_3 = report_line(empty_record)
    print(f"Expected Empty: \n{expected_empty}")
    print(f"\nResult Empty: \n{result_3}\n\nStatus: {"PASS" if result_3 == expected_empty else "FAIL"}\n")
    print(f"{"="*20}\n")

if __name__ == "__main__":
    main()