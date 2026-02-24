"""Command-line entry point for encryption."""
import argparse
import logging

from . import core


def main():
    logging.basicConfig(level=logging.INFO)
    parser = argparse.ArgumentParser(
        description="Encrypt a file using AES-256 with a password"
    )
    parser.add_argument("file", help="path to the file to encrypt")
    parser.add_argument(
        "-p",
        "--password",
        help="encryption password (will prompt if omitted)",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="output encrypted file path (defaults to <file>.enc)",
    )
    args = parser.parse_args()

    try:
        out = core.encrypt_file(
            args.file, password=args.password, output_path=args.output
        )
        print(f"\n✅ File encrypted successfully! output: {out}")
    except Exception as e:
        logging.error("encryption failed: %s", e)
        exit(1)
