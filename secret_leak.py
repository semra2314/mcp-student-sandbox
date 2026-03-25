import os


def get_aws_secret_key():
    """Read AWS secret key from environment variable."""
    key = os.getenv("AWS_SECRET_KEY")
    if not key:
        raise EnvironmentError("AWS_SECRET_KEY is not set in environment")
    return key


def connect():
    key = get_aws_secret_key()
    print("Connecting with masked AWS key:", key[:4] + "..." + key[-4:])


def check_for_hardcoded_secret():
    """Detect hard-coded secret in this module (security check)."""
    module_text = open(__file__, "r", encoding="utf-8").read()
    if "AWS_SECRET_KEY" in module_text and "os.getenv" not in module_text:
        return True
    return False


if __name__ == "__main__":
    if check_for_hardcoded_secret():
        print("Warning: hardcoded AWS secret key found. Please remove before commit.")
    try:
        connect()
    except Exception as e:
        print("Error:", e)

