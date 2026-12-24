"""Safe command-line interface for the Week 1 Python milestone."""
from getpass import getpass
from passguard import analyze_password


def main():
    password = getpass("Enter a password to assess (input hidden): ")
    result = analyze_password(password)
    print(f"\nStrength: {result['strength']}")
    print(f"Rules passed: {result['score']}/{result['max_score']}")
    for tip in result["tips"]:
        print(f"- {tip}")
    # Best-effort removal of the local reference; Python strings are immutable.
    del password


if __name__ == "__main__":
    main()
