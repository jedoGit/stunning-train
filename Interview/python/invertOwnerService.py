# 9.  Invert service → owner into owner → list of services (dict). Key idea: setdefault(owner, []).append(service).

# Sample input:
# service_to_owner = {
#     "auth-service": "Alice",
#     "billing-service": "Bob",
#     "notification-service": "Alice",
#     "search-service": "Charlie",
#     "analytics-service": "Bob",
#     "payment-service": "Alice"
# }

# Sample output
# {
#     'Alice': ['auth-service', 'notification-service', 'payment-service'],
#     'Bob': ['billing-service', 'analytics-service'],
#     'Charlie': ['search-service']
# }



from collections import defaultdict


def invert_using_standard_dict(owners: dict[str, str]) -> dict[str, list[str]]:
    result = {}
    # setdefault always creates the default, in this case the empty list even if the key already exists.
    # If the key already exists, it immediately garbage collect the newly created list and return the list pointed by the key.
    # performance wise, if you do this 10,000 times, there will be overhead of doing it 10,000 times.
    for service, owner in owners.items():
        result.setdefault(owner, []).append(service)
    return result

def invert_using_default_dict(owners: dict[str, str]) -> dict[str, list[str]]:
    result = defaultdict(list)
    # defaultdict, if the key does not exist, it will return the an empty list as default,
    # else it will return the list pointed by the key. so, for 10,000 records, defaultdict does not create the default list every iteration, only when the key does not exist.
    for service, owner in owners.items():
        result[owner].append(service)
    return dict(result)

def main():
    service_to_owner = {
        "auth-service": "Alice",
        "billing-service": "Bob",
        "notification-service": "Alice",
        "search-service": "Charlie",
        "analytics-service": "Bob",
        "payment-service": "Alice"
    }

    invert1 = invert_using_standard_dict(service_to_owner)
    invert2 = invert_using_default_dict(service_to_owner)

    print(f"Standard Dictionary: {invert1}")
    print(f"Default Dictionary: {invert2}")


if __name__ == "__main__":
    main()


