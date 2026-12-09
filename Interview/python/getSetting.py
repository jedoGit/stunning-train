# 23.  Read a nested config key like "db.port", with a default (try / except). Key idea: catch KeyError and TypeError.

# app_config: dict[str, Any] = {
#     "app": {
#         "name": "billing-service",
#         "debug": False,
#         "retries": 0,
#     },
#     "db": {
#         "primary": {
#             "host": "10.0.1.50",
#             "port": 5432,
#         },
#         "replicas": ["10.0.1.51", "10.0.1.52"],
#         "ssl": None,
#     },
# }

from typing import Any
import traceback

def get_setting(config: dict[str, Any], path: str, default: Any = None) -> Any:
    try:
        current: Any = config
        for key in path.split("."):
            current = current[key]
        return current
    except (KeyError, TypeError):
        # traceback.print_exc()
        return default

def main():

    app_config: dict[str, Any] = {
        "app": {
            "name": "billing-service",
            "debug": False,
            "retries": 0,
        },
        "db": {
            "primary": {
                "host": "10.0.1.50",
                "port": 5432,
            },
            "replicas": ["10.0.1.51", "10.0.1.52"],
            "ssl": None,
        },
    }

    test_cases: list[tuple[dict[str, Any], str, Any, Any]] = [
        # 1. Valid Deeply Nested Key & List Value
        (app_config, "db.primary.port", 3306, 5432),
        (app_config, "db.replicas", [], ["10.0.1.51", "10.0.1.52"]),
        # 2. Valid Top-Level Key
        (app_config, "app", None, app_config["app"]),
        # 3. Valid Key with Falsy Value (Should NOT fall back to default)
        (app_config, "app.debug", True, False),
        (app_config, "app.retries", 3, 0),
        (app_config, "db.ssl", "require", None),
        # 4. Missing Key -> Triggers KeyError
        (app_config, "db.primary.timeout", 30, 30),
        (app_config, "cache.redis.host", "localhost", "localhost"),
        # 5. Traversing Through Non-Dicts -> Triggers TypeError
        (app_config, "db.primary.port.number", 80, 80),
        (app_config, "db.ssl.mode", "disable", "disable"),
        (app_config, "db.replicas.host", "none", "none"),
        # 6. Empty Config
        ({}, "db.port", 5432, 5432),
    ]

    for config, path, default, expected in test_cases:
        result = get_setting(config, path, default)
        print(f"{path}: {result}")
        assert (
            result == expected
        ), f"Failed on {path!r}: expected {expected!r}, got {result!r}"

    print("All nested config tests passed!")


if __name__ == "__main__":
    main()