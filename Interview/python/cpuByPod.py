# 8.  Total CPU per pod from pairs like ("api-1", 0.5) (dict). Key idea: d.get(pod, 0) + cpu.

# Sample input:
# pod_metrics = [
#     ("api-1", 0.5),
#     ("worker-1", 1.2),
#     ("api-1", 0.3),
#     ("db-1", 2.0),
#     ("worker-1", 0.8),
#     ("api-1", 0.2),
# ]

# Sample output:
#  { "api-1": 1.0, "worker-1": 2.0, "db-1": 2.0}


def cpu_by_pod(samples: list[tuple[str, int]]) -> dict[str, int]: 
    output = {}

    for pod, cpu in samples:
        output[pod] = output.get(pod, 0) + cpu

    return output

def main():

    pod_metrics = [
        ("api-1", 0.5),
        ("worker-1", 1.2),
        ("api-1", 0.3),
        ("db-1", 2.0),
        ("worker-1", 0.8),
        ("api-1", 0.2),
    ]

    output = {}
    output = cpu_by_pod(pod_metrics)

    print(f"Samples: {pod_metrics}")
    print(f"CPU By Pod: {output}")

if __name__ == "__main__":
    main()
