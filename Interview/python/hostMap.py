# 27.  Pair host names with IP addresses (zip). Key idea: dict(zip(a, b)), after checking the lengths match.

# Test cases
#     hosts = [
#         "prod-us-east-1a-web-01.internal",
#         "prod-us-east-1b-web-02.internal",
#         "prod-us-east-1a-db-primary.internal",
#         "prod-us-east-1b-db-replica.internal",
#     ]
#     ips = [
#         "10.240.12.104",
#         "10.240.13.88",
#         "10.240.20.5",
#         "10.240.21.6",
#     ]
#     expected = {
#         "prod-us-east-1a-web-01.internal": "10.240.12.104",
#         "prod-us-east-1b-web-02.internal": "10.240.13.88",
#         "prod-us-east-1a-db-primary.internal": "10.240.20.5",
#         "prod-us-east-1b-db-replica.internal": "10.240.21.6",
#     }

def host_map(hosts: list[str], ips: list[str]) -> dict[str, str]:
    if len(hosts) != len(ips):
        raise ValueError("Hosts and IPs vary in length")
    return dict(zip(hosts, ips))

def main():
    hosts = [
            "prod-us-east-1a-web-01.internal",
            "prod-us-east-1b-web-02.internal",
            "prod-us-east-1a-db-primary.internal",
            "prod-us-east-1b-db-replica.internal",
        ]
    ips = [
            "10.240.12.104",
            "10.240.13.88",
            "10.240.20.5",
            "10.240.21.6",
        ]

    result = host_map(hosts, ips)
    print(f"Host Map: {result}")

    hosts2 = ["corp-laptop-jdoe", "corp-printer-floor3", "corp-voip-lobby"]
    ips2 = ["172.16.45.102", "172.16.45.200"]  # Missing IP for the VoIP phone

    result2 = host_map(hosts2, ips2)
    print(f"Host Map: {result2}")

if __name__ == "__main__":
    main()