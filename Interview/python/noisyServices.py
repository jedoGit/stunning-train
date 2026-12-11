# 26.  Keep only services with an error rate above 1% (dict comprehension). Key idea: filter inside the comprehension; guard against zero requests.

# # 1. Standard Mix: Above 1%, Below 1%, and Exact 1% Boundary
# services = {
#     "auth": {"errors": 5, "requests": 200},  # 2.5% -> Keep
#     "payments": {"errors": 1, "requests": 100},  # 1.0% -> Exclude (not > 1%)
#     "search": {"errors": 2, "requests": 500},  # 0.4% -> Exclude
#     "checkout": {"errors": 15, "requests": 1000},  # 1.5% -> Keep
# }

# expected = {
#     "auth": 0.025,
#     "checkout": 0.015,
# }
# assert high_error_services(services) == expected

# # 2. Edge Case: Zero Requests (Must not raise ZeroDivisionError)
# zero_traffic = {
#     "analytics": {"errors": 0, "requests": 0},  # 0 requests -> Exclude safely
#     "billing": {"errors": 5, "requests": 0},  # Malformed 0 -> Exclude safely
#     "api": {"errors": 2, "requests": 100},  # 2.0% -> Keep
# }
# assert high_error_services(zero_traffic) == {"api": 0.02}

# # 3. Boundary Precision: Just Above vs. Just Below 1%
# precision_cases = {
#     "just_below": {"errors": 99, "requests": 10000},  # 0.99% -> Exclude
#     "exact_one": {"errors": 100, "requests": 10000},  # 1.00% -> Exclude
#     "just_above": {"errors": 101, "requests": 10000},  # 1.01% -> Keep
# }
# assert high_error_services(precision_cases) == {"just_above": 0.0101}

# # 4. Edge Case: All Healthy or Empty Input
# assert high_error_services({"cdn": {"errors": 0, "requests": 5000}}) == {}
# assert high_error_services({}) == {}

def noisy_services(metrics: dict[str, dict[str, int]]) -> dict[str, float]:
    # Keep only services with an error rate above 1% (dict comprehension). Key idea: filter inside the comprehension; guard against zero requests.
    # compute rate using the walrus operator ":="

    return {   
        service: rate
        for service, data in metrics.items() 
        if data.get("requests", 0) > 0 
        and (rate := data.get("errors", 0) / data["requests"]) > 0.01
    }

def main():
    service_list = [
        {
            "auth": {"errors": 5, "requests": 200},  # 2.5% -> Keep
            "payments": {"errors": 1, "requests": 100},  # 1.0% -> Exclude (not > 1%)
            "search": {"errors": 2, "requests": 500},  # 0.4% -> Exclude
            "checkout": {"errors": 15, "requests": 1000},  # 1.5% -> Keep
        },
        {
            "analytics": {"errors": 0, "requests": 0},  # 0 requests -> Exclude safely
            "billing": {"errors": 5, "requests": 0},  # Malformed 0 -> Exclude safely
            "api": {"errors": 2, "requests": 100},  # 2.0% -> Keep
        },
        {
            "just_below": {"errors": 99, "requests": 10000},  # 0.99% -> Exclude
            "exact_one": {"errors": 100, "requests": 10000},  # 1.00% -> Exclude
            "just_above": {"errors": 101, "requests": 10000},  # 1.01% -> Keep
        },
        {"cdn": {"errors": 0, "requests": 5000}},
        {}
    ]

    for services in service_list:
        result = noisy_services(services)
        print(f"Noisy Services:  {result}")

if __name__ == "__main__":
    main()