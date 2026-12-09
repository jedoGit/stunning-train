# 24.  Parse "key = value" config lines, skipping blanks and comments (strings). Key idea: str.partition("=") splits only on the first equals sign.

# 1. Realistic Multiline Config String
# raw_config = """
# # Database configuration
   
#    # Indented comment
# host = localhost
# port=5432
#   timeout  =   30  
# db_url = postgres://user:pass@localhost:5432/mydb?sslmode=require
# api_token = abc123== 
# empty_val = 
# """

# expected = {
#     "host": "localhost",
#     "port": "5432",
#     "timeout": "30",
#     "db_url": "postgres://user:pass@localhost:5432/mydb?sslmode=require",
#     "api_token": "abc123==",
#     "empty_val": "",
# }


def parse_config(text: str) -> dict[str, str]:
    config = {}

    # Let's split the multiline string
    for line in text.splitlines():
        # String the line before processing it
        line = line.strip()
        # Check if the first char of the line is "#" or if line is blank, if so, continue
        if not line or line.startswith("#"):
            continue
        # We'll need to parse the line that has "=". Use partition to find the first "=", which is the expected format
        key, sep, val = line.partition("=")
        # After partintioning, we'll start adding to our config dictionary
        if sep:
            key_clean = key.strip()
            val_clean = val.strip()
            config[key_clean] = val_clean

    return config

def main():
    raw_config = """
        # Database configuration
        
        # Indented comment
        host = localhost
        port=5432
        timeout  =   30  
        db_url = postgres://user:pass@localhost:5432/mydb?sslmode=require
        api_token = abc123== 
        empty_val = 
        """

    result = parse_config(raw_config)

    print(f"Parsed Config: {result}")


if __name__ == "__main__":
    main()
