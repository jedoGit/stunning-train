# 12.  Top two error codes from lines like "ERROR 503 upstream down" (Counter). Key idea: split, then most_common(2).

# sample input
# realistic_logs = """
# 2026-12-02T05:50:01.112Z [auth-service] INFO 200 req_id=a1b2c3 user=jdoe login_success latency=42ms
# 2026-12-02T05:50:03.409Z [gateway] ERROR 503 upstream down host=10.0.14.22 route=/api/v1/checkout
# 2026-12-02T05:50:05.881Z [billing] WARN 429 rate limit approaching client_ip=192.168.1.45
# 2026-12-02T05:50:08.019Z [catalog] ERROR 404 product_not_found sku=SKU-99812
# 2026-12-02T05:50:11.230Z [gateway] ERROR 503 upstream down host=10.0.14.22 route=/api/v1/cart
# 2026-12-02T05:50:14.502Z [healthcheck] INFO 200 ok service=postgres-primary
# 2026-12-02T05:50:19.774Z [orders] ERROR 500 internal server error trace_id=99f8e7d6
# 2026-12-02T05:50:22.105Z [catalog] ERROR 404 product_not_found sku=SKU-10442
# 2026-12-02T05:50:25.631Z [gateway] ERROR 503 database timeout host=10.0.14.25
# 2026-12-02T05:50:28.910Z [auth-service] ERROR 401 invalid_token user=guest
# 2026-12-02T05:50:31.004Z [gateway] ERROR 503 upstream down host=10.0.14.22 route=/api/v1/checkout
# 2026-12-02T05:50:34.449Z [catalog] ERROR 404 asset_missing path=/images/banner.webp
# 2026-12-02T05:50:39.120Z [orders] DEBUG 200 payload_validated size=1.4kb
# 2026-12-02T05:50:42.883Z [gateway] ERROR 502 bad gateway host=10.0.14.29
# """


from collections import Counter

def errors_codes(log: str) -> Counter:
    # Using list comprehension, split each lines in the multi-line input. For each line, split the string and check if element 2 is "ERROR"
    # if so, save element 3 which is the code.
    # := (Walrus operator): Splits line into parts once inside the condition so you don't have to call line.split() multiple times.

    # 1. split the logs into lines and read each lines
    # 2. split the lines into words and assign to the variable parts using := operator. We're using conditional here to only add the element to the code list)
    # 3. if the conditional matches, we'll grab the 3rd element in the parts, which is the line we split
    codes = [ parts[3] 
            for line in log.splitlines() 
            if len(parts := line.split()) > 3 and parts[2] == "ERROR" 
            ]

    return Counter(codes)

def top_errors(log: str, k: int = 2) -> list[tuple[str, int]]:
    return errors_codes(log).most_common(k)

def main():

    logs = """
        2026-12-02T05:50:01.112Z [auth-service] INFO 200 req_id=a1b2c3 user=jdoe login_success latency=42ms
        2026-12-02T05:50:03.409Z [gateway] ERROR 503 upstream down host=10.0.14.22 route=/api/v1/checkout
        2026-12-02T05:50:05.881Z [billing] WARN 429 rate limit approaching client_ip=192.168.1.45
        2026-12-02T05:50:08.019Z [catalog] ERROR 404 product_not_found sku=SKU-99812
        2026-12-02T05:50:11.230Z [gateway] ERROR 503 upstream down host=10.0.14.22 route=/api/v1/cart
        2026-12-02T05:50:14.502Z [healthcheck] INFO 200 ok service=postgres-primary
        2026-12-02T05:50:19.774Z [orders] ERROR 500 internal server error trace_id=99f8e7d6
        2026-12-02T05:50:22.105Z [catalog] ERROR 404 product_not_found sku=SKU-10442
        2026-12-02T05:50:25.631Z [gateway] ERROR 503 database timeout host=10.0.14.25
        2026-12-02T05:50:28.910Z [auth-service] ERROR 401 invalid_token user=guest
        2026-12-02T05:50:31.004Z [gateway] ERROR 503 upstream down host=10.0.14.22 route=/api/v1/checkout
        2026-12-02T05:50:34.449Z [catalog] ERROR 404 asset_missing path=/images/banner.webp
        2026-12-02T05:50:39.120Z [orders] DEBUG 200 payload_validated size=1.4kb
        2026-12-02T05:50:42.883Z [gateway] ERROR 502 bad gateway host=10.0.14.29
        """

    k = 2
    top_errors_codes = top_errors(logs, k)
    all_errors_codes = errors_codes(logs)

    print(f"All Error Codes: {list(all_errors_codes.items())}")
    print(f"Top {k} Error Codes: {top_errors_codes}")



if __name__ == "__main__":
    main()