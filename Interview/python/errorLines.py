# 20.  Line numbers, starting at 1, of lines that contain "ERROR" (enumerate). Key idea: enumerate(lines, start=1).

# lines = [
#     "2026-12-07 06:00:01 INFO  Starting worker process",
#     "2026-12-07 06:00:02 WARN  Cache miss for user_42",
#     "2026-12-07 06:00:03 ERROR Database connection timed out",
#     "2026-12-07 06:00:04 INFO  Retrying connection (attempt 1)",
#     "2026-12-07 06:00:05 ERROR Max retries exceeded; shutting down",
# ]

# # Expected Output
# expected = [3, 5]

def error_lines(lines: list[str]) -> list[int]:
    res = [index for index, line in enumerate(lines, start=1) if "ERROR" in line.strip()]
    return res

def main():

    lines = [
        "2026-12-07 06:00:01 INFO  Starting worker process",
        "2026-12-07 06:00:02 WARN  Cache miss for user_42",
        "2026-12-07 06:00:03 ERROR Database connection timed out",
        "2026-12-07 06:00:04 INFO  Retrying connection (attempt 1)",
        "2026-12-07 06:00:05 ERROR Max retries exceeded; shutting down",
    ]

    # Expected Output
    expected = [3, 5]

    result = error_lines(lines)

    print(f"Result: {result}, Expected: {expected}")


if __name__ == "__main__":
    main()
