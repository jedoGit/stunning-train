# 17.  Run jobs in order; retry a failed job once at the back of the queue (deque). Key idea: popleft, then append to retry.

# sample input:

# # Test 1: Standard middle job fails once
# assert run_jobs(["A", "B", "C"], {"B"}) == ["A", "C", "B"]

# # Test 2: Multiple jobs fail once (order of retries preserved)
# assert run_jobs(["A", "B", "C", "D"], {"A", "C"}) == ["B", "D", "A", "C"]

# # Test 3: All jobs fail once (entire queue cycles once, order stays the same)
# assert run_jobs(["A", "B", "C"], {"A", "B", "C"}) == ["A", "B", "C"]

# # Test 4: No jobs fail (standard FIFO)
# assert run_jobs(["A", "B", "C"], set()) == ["A", "B", "C"]

# # Test 5: Empty job list & non-existent job in fails_once
# assert run_jobs([], {"X"}) == []

from collections import deque

# This is simulating a list of job and some of the job failed once.
def run_jobs(jobs: list[str], fails_once: set[str]) -> list[str]:
    # using deque, create a deque from the input jobs list
    q = deque(jobs)
    # we'll use set to keep track of the jobs that we have not retried
    retried = set()
    # we'll capture the jobs we ran in order
    done = []

    # Let's check the queue is not empty
    while q:
        # Simulate running a job by popping from left of queue and running the job
        job = q.popleft()
        # job = execute(q.popleft())... This is just a simulation.. not needed for the code

        # Once the function executing the job completes, check if it failed once and if we have not retried it, 
        # if so, add to the retried set and add it to the back of the queue so we run it again
        # if job did not fail, then just append it to the done list... this simulates successful runs.
        if job in fails_once and job not in retried:
            retried.add(job)
            q.append(job)
        else:
            done.append(job)

    return done


def main():
    test_input = [ 
        (["A", "B", "C"], {"B"}, ["A", "C", "B"]), 
        (["A", "B", "C", "D"], {"A", "C"}, ["B", "D", "A", "C"]),
        (["A", "B", "C"], {"A", "B", "C"}, ["A", "B", "C"]),
        (["A", "B", "C"], set(), ["A", "B", "C"]),
        ([], {"X"}, [])
    ]

    for jobs, fails_once, expected in test_input:
        print(f"Run Jobs completion status: {run_jobs(jobs, fails_once)}, Expected status: {expected}")

if __name__ == "__main__":
    main()

