
import argparse
from .core import (
    sha256_text,
    sha256_file,
    verify_text,
    verify_file,
)

def main():
    parser = argparse.ArgumentParser(
        prog="sha256",
        description="SHA-256 hashing toolkit"
    )

    sub = parser.add_subparsers(dest="command", required=True)

    text = sub.add_parser("text", help="Hash text")
    text.add_argument("value")

    file = sub.add_parser("file", help="Hash a file")
    file.add_argument("path")

    verify = sub.add_parser("verify", help="Verify a file")
    verify.add_argument("path")
    verify.add_argument("--expected", required=True)

    args = parser.parse_args()

    try:
        if args.command == "text":
            print(sha256_text(args.value))

        elif args.command == "file":
            print(sha256_file(args.path))

        elif args.command == "verify":
            valid = verify_file(args.path, args.expected)

            if valid:
                print("VALID: SHA-256 matches.")
            else:
                print("INVALID: SHA-256 does not match.")
                raise SystemExit(1)

    except OSError as error:
        parser.exit(2, f"Error: {error}\n")

if __name__ == "__main__":
    main()
