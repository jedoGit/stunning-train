# 28.  Release gate: every pod ready and no critical CVE (any / all). Key idea: all() for every, any() for at least one.

    # pods = [
    #     {"name": "auth-service-7b9f", "ready": True},
    #     {"name": "payment-worker-4x2k", "ready": True},
    #     {"name": "api-gateway-9m1p", "ready": True},
    # ]
    # cves = [
    #     {"id": "CVE-2026-0412", "severity": "LOW"},
    #     {"id": "CVE-2026-0891", "severity": "MEDIUM"},
    #     {"id": "CVE-2026-1104", "severity": "HIGH"}, # High is allowed, only Critical blocks
    # ]

    # pods = [
    #     {"name": "auth-service-7b9f", "ready": True},
    #     {"name": "payment-worker-4x2k", "ready": False}, # Unready pod
    #     {"name": "api-gateway-9m1p", "ready": True},
    # ]
    # cves = [{"id": "CVE-2026-0412", "severity": "LOW"}]


def ready_to_release(pods: list[dict[str, str | bool]], cves: list[dict[str, str]]) -> bool:
    # create a list of the pod's "ready" state. all() return true if all elements in the list evaluates to true
    ready_state_pods_tuple = (p["ready"] for p in pods)
    all_ready = all(ready_state_pods_tuple)
    # create a list of the pod's CVE severity. any() returns true if at least 1 element in the list evaluates to true
    crit_cves_tuple = (c["severity"].lower() == "critical" for c in cves)
    no_critical = not any(crit_cves_tuple) 
    return all_ready and no_critical

def main():
    pods_happy = [
        {"name": "auth-service-7b9f", "ready": True},
        {"name": "payment-worker-4x2k", "ready": True},
        {"name": "api-gateway-9m1p", "ready": True},
    ]
    cves_happy = [
        {"id": "CVE-2026-0412", "severity": "LOW"},
        {"id": "CVE-2026-0891", "severity": "MEDIUM"},
        {"id": "CVE-2026-1104", "severity": "HIGH"}, # High is allowed, only Critical blocks
    ]

    res_happy = ready_to_release(pods_happy, cves_happy)
    print(f"Pods: {pods_happy}")
    print(f"CVEs: {cves_happy}")
    print(f"Ready to release (Happy): {res_happy}")
    print(f'{"==" * 30 }')

    pods_one_fail = [
        {"name": "auth-service-7b9f", "ready": True},
        {"name": "payment-worker-4x2k", "ready": False}, # Unready pod
        {"name": "api-gateway-9m1p", "ready": True},
    ]
    cves_one_fail = [{"id": "CVE-2026-0412", "severity": "LOW"}]

    res_one_fail = ready_to_release(pods_one_fail, cves_one_fail)

    print(f"Pods: {pods_one_fail}")
    print(f"CVEs: {cves_one_fail}")
    print(f"Ready to release (One Failure): {res_one_fail}")
    print(f'{"==" * 30 }')

if __name__ == "__main__":
    main()