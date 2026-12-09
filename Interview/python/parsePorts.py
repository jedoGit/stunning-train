# 22.  Parse port numbers; keep the good ones and collect the bad ones (try / except). Key idea: out of range raises ValueError too.

# raw_config = [
#     "80",  # Valid (HTTP)
#     "443",  # Valid (HTTPS)
#     " 8080 ",  # Valid (int() handles surrounding whitespace)
#     "0",  # Invalid (Out of range: below 1)
#     "65536",  # Invalid (Out of range: above 65535)
#     "-22",  # Invalid (Negative number)
#     "abc",  # Invalid (Non-numeric text)
#     "80.5",  # Invalid (Float string)
#     "",  # Invalid (Empty string)
# ]

import traceback

def parse_ports(values: list[str]) -> tuple[list[int], list[str]]:
    good, bad = [], []

    for value in values:
        try:
            port = int(value)
            if not 1 <= port <= 65535:
                raise ValueError(f"Out of range: {port}")
            good.append(port)
        except ValueError:
            traceback.format_exc()
            bad.append(value)

    return good, bad

def main():

    raw_config = [
        "80",  # Valid (HTTP)
        "443",  # Valid (HTTPS)
        " 8080 ",  # Valid (int() handles surrounding whitespace)
        "0",  # Invalid (Out of range: below 1)
        "65536",  # Invalid (Out of range: above 65535)
        "-22",  # Invalid (Negative number)
        "abc",  # Invalid (Non-numeric text)
        "80.5",  # Invalid (Float string)
        "",  # Invalid (Empty string)
    ]

    valid, invalid = parse_ports(raw_config)
    print(f"Raw Config: {raw_config}")
    print(f"Valid Ports: {valid}, Invalid Ports: {invalid}")


if __name__ == "__main__":
    main()
