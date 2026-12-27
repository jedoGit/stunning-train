# 35.  Names of failed jobs in a pipeline result (json). Key idea: json.loads, then .get() with defaults for missing keys.

# sample_json = 
# {
#   "pipeline": "release-v1.4.2",
#   "stages": [
#     {
#       "name": "build",
#       "jobs": [
#         {
#           "name": "compile-backend",
#           "status": "passed"
#         },
#         {
#           "name": "build-container",
#           "status": "failed"
#         }
#       ]
#     },
#     {
#       "name": "test",
#       "jobs": [
#         {
#           "name": "unit-tests",
#           "status": "passed"
#         },
#         {
#           "name": "integration-tests",
#           "status": "failed"
#         },
#         {
#           "name": "lint-check"
#         }
#       ]
#     },
#     {
#       "name": "deploy"
#     }
#   ]
# }

        # { "jobs": [{"name": "build", "status": "passed"}, 
        #   {"name": "test", "status": "failed"}, 
        #   {"name": "deploy", "status": "failed"}]
        # }

        # [jobs for jobs in data.get("jobs", []) if jobs.get("status").lower() == "failed"]

import json

def failed_jobs(json_text: dict[str, list[str, str]]) -> list[str]:
    data = json.loads(json_text)

    failed_jobs = [jobs["name"]
                   for stage in data.get("stages", [])
                   for jobs in stage.get("jobs", [])
                    if jobs.get("status") == "failed"]

    return failed_jobs


def main():

    sample_json = """
        {
            "pipeline": "release-v1.4.2",
            "stages": [
                {
                "name": "build",
                "jobs": [
                    {
                    "name": "compile-backend",
                    "status": "passed"
                    },
                    {
                    "name": "build-container",
                    "status": "failed"
                    }
                ]
                },
                {
                "name": "test",
                "jobs": [
                    {
                    "name": "unit-tests",
                    "status": "passed"
                    },
                    {
                    "name": "integration-tests",
                    "status": "failed"
                    },
                    {
                    "name": "lint-check"
                    }
                ]
                },
                {
                "name": "deploy"
                }
            ]
        }
    """
    res = failed_jobs(sample_json)

    print(f"Failed Jobs: {res}")

if __name__ == "__main__":
    main()