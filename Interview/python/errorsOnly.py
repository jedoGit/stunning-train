# 36.  Yield only error lines, without loading the whole file (generator). Key idea: yield makes a function lazy.

    # log_stream = io.StringIO(
    #     "INFO: Server started\n"
    #     "ERROR: Database connection failed\n"
    #     "WARN: High memory usage\n"
    #     "ERROR: Timeout on /api/v1/users\n"
    # )

import io
from typing import Iterable


def errors_only(lines: Iterable[str]) -> Iterable[str]:
    for line in lines:
        if "ERROR" in line:
            yield line.strip("\n")

def main():

    log_stream = io.StringIO(
        "INFO: Server started\n"
        "ERROR: Database connection failed\n"
        "WARN: High memory usage\n"
        "ERROR: Timeout on /api/v1/users\n"
    )

    res = list(errors_only(log_stream))

    print(f"Errors Only: {res}")


if __name__ == "__main__":
    main()