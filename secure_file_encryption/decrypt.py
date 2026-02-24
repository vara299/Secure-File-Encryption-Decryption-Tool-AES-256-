"""Command-line entry point for decryption."""
import argparse
import logging

from . import core


def main():
    logging.basicConfig(level=logging.INFO)
    parser = argparse.ArgumentParser(
        description="Decrypt a file previously encrypted with encrypt.py"
    )
    parser.add_argument("file", help="path to the encrypted file (.enc)")
    parser.add_argument(
        "-p",
        "--password",
        help="decryption password (will prompt if omitted)",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="output decrypted file path (defaults to <file>_decrypted)",
    )
    args = parser.parse_args()

    try:
        out = core.decrypt_file(
            args.file, password=args.password, output_path=args.output
        )
        print(f"\n✅ File decrypted successfully! output: {out}")
    except Exception as e:
        logging.error("decryption failed: %s", e)
        exit(1)
