import os
import tempfile
import subprocess
import sys

import pytest

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__) + "/..")
PYTHON = sys.executable


def run_cmd(args, input_text=None):
    proc = subprocess.run(
        [PYTHON] + args,
        cwd=SCRIPT_DIR,
        input=input_text,
        text=True,
        capture_output=True,
    )
    return proc


def test_encrypt_decrypt_cli(tmp_path):
    sample = tmp_path / "foo.txt"
    sample.write_text("bar")
    # encrypt
    proc = run_cmd(["encrypt.py", str(sample)], input_text="strongpassword123\n")
    assert proc.returncode == 0
    assert "File encrypted successfully" in proc.stdout
    enc_file = str(sample) + ".enc"
    assert os.path.exists(enc_file)
    # decrypt
    proc2 = run_cmd(["decrypt.py", enc_file], input_text="strongpassword123\n")
    assert proc2.returncode == 0
    assert "File decrypted successfully" in proc2.stdout


def test_cli_file_not_found():
    proc = run_cmd(["encrypt.py", "/no/such/path"])
    assert proc.returncode != 0
    # error may be logged rather than printed verbatim
    assert "encryption failed" in proc.stderr.lower() or "file not found" in proc.stderr.lower()
