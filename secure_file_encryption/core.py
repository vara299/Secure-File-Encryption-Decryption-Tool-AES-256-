import os
import base64
import logging
from getpass import getpass
from typing import Optional

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet


logger = logging.getLogger(__name__)

DEFAULT_ITERATIONS = 100000
MIN_PASSWORD_LENGTH = 12


def _derive_key(password: str, salt: bytes, iterations: int) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=iterations,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    # attempt to zero out intermediate values (best effort)
    del kdf
    return key


def _get_password(prompt: str = "Password: ") -> str:
    # try secure prompt, fallback to plain input for non-tty
    try:
        return getpass(prompt)
    except Exception:
        # could be non-tty, read from stdin
        print("Warning: input is not a TTY, password will be echoed")
        return input(prompt)


def _check_password_strength(password: str) -> bool:
    if len(password) < MIN_PASSWORD_LENGTH:
        return False
    # additional checks could go here (digits, symbols, etc.)
    return True


def encrypt_file(
    input_path: str,
    password: Optional[str] = None,
    output_path: Optional[str] = None,
    iterations: int = DEFAULT_ITERATIONS,
) -> str:
    """Encrypt a file with a password and return path to encrypted file."""
    input_path = os.path.expanduser(input_path)
    input_path = os.path.normpath(input_path)
    if not os.path.isfile(input_path):
        raise FileNotFoundError(input_path)

    if password is None:
        password = _get_password("Enter encryption password: ")

    if not _check_password_strength(password):
        raise ValueError(
            f"Password must be at least {MIN_PASSWORD_LENGTH} characters"
        )

    if output_path is None:
        output_path = input_path + ".enc"
    else:
        output_path = os.path.expanduser(output_path)
        output_path = os.path.normpath(output_path)

    if os.path.exists(output_path):
        raise FileExistsError(f"Output file {output_path} already exists")

    salt = os.urandom(16)
    key = _derive_key(password, salt, iterations)
    fernet = Fernet(key)

    with open(input_path, "rb") as f_in:
        data = f_in.read()

    encrypted_data = fernet.encrypt(data)

    with open(output_path, "wb") as f_out:
        f_out.write(salt + encrypted_data)

    # clear sensitive vars
    del password, key, data

    logger.info("encrypted %s -> %s", input_path, output_path)
    return output_path


def decrypt_file(
    input_path: str,
    password: Optional[str] = None,
    output_path: Optional[str] = None,
    iterations: int = DEFAULT_ITERATIONS,
) -> str:
    """Decrypt a file and return path to decrypted file."""
    input_path = os.path.expanduser(input_path)
    input_path = os.path.normpath(input_path)
    if not os.path.isfile(input_path):
        raise FileNotFoundError(input_path)

    if password is None:
        password = _get_password("Enter decryption password: ")

    if output_path is None:
        output_path = input_path.replace(".enc", "_decrypted")
    else:
        output_path = os.path.expanduser(output_path)
        output_path = os.path.normpath(output_path)

    if os.path.exists(output_path):
        raise FileExistsError(f"Output file {output_path} already exists")

    with open(input_path, "rb") as f_in:
        salt = f_in.read(16)
        encrypted_data = f_in.read()

    key = _derive_key(password, salt, iterations)
    fernet = Fernet(key)

    try:
        decrypted = fernet.decrypt(encrypted_data)
    except Exception as e:
        logger.error("decryption failed: %s", e)
        raise

    with open(output_path, "wb") as f_out:
        f_out.write(decrypted)

    del password, key, decrypted

    logger.info("decrypted %s -> %s", input_path, output_path)
    return output_path
