# 18.  Sort pods by restarts, highest first, then by name (sorted). Key idea: negate the number to reverse only that part.

# Sample Input
# pods = [
#     {"name": "frontend-web-7d8f9", "restarts": 0},
#     {"name": "auth-service-5b6c4", "restarts": 4},
#     {"name": "payment-worker-9a1b2", "restarts": 12},
#     {"name": "auth-service-1x2y3", "restarts": 4},
#     {"name": "redis-cache-0", "restarts": 0},
#     {"name": "billing-cron-8z9w0", "restarts": 4},
# ]

# # Expected Output
# expected = [
#     {"name": "payment-worker-9a1b2", "restarts": 12}, # Highest restarts
#     {"name": "auth-service-1x2y3", "restarts": 4},    # Tie-breaker: '1' < '5'
#     {"name": "auth-service-5b6c4", "restarts": 4},    # Tie-breaker: 'a' < 'b'
#     {"name": "billing-cron-8z9w0", "restarts": 4},
#     {"name": "frontend-web-7d8f9", "restarts": 0},    # Zero restarts, 'f' < 'r'
#     {"name": "redis-cache-0", "restarts": 0},
# ]


def by_restarts(pods: list[dict[str, str | int]]) -> list[dict[str, str | int]]:
    return sorted(pods, key=lambda p: (-p["restarts"], p["name"]))

def main():
    pods = [
        {"name": "frontend-web-7d8f9", "restarts": 0},
        {"name": "auth-service-5b6c4", "restarts": 4},
        {"name": "payment-worker-9a1b2", "restarts": 12},
        {"name": "auth-service-1x2y3", "restarts": 4},
        {"name": "redis-cache-0", "restarts": 0},
        {"name": "billing-cron-8z9w0", "restarts": 4},
    ]

    expected = [
        {"name": "payment-worker-9a1b2", "restarts": 12}, # Highest restarts
        {"name": "auth-service-1x2y3", "restarts": 4},    # Tie-breaker: '1' < '5'
        {"name": "auth-service-5b6c4", "restarts": 4},    # Tie-breaker: 'a' < 'b'
        {"name": "billing-cron-8z9w0", "restarts": 4},
        {"name": "frontend-web-7d8f9", "restarts": 0},    # Zero restarts, 'f' < 'r'
        {"name": "redis-cache-0", "restarts": 0},
    ]

    sorted_by_restarts = by_restarts(pods)

    for index, pod in enumerate(sorted_by_restarts):
        print(f"Result: {pod}, Test Result: {"PASS" if pod == expected[index] else "FAIL"}")

if __name__ == "__main__":
    main()