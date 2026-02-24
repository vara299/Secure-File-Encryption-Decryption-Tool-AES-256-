# Secure File Encryption & Decryption Tool

This project provides AES-256 encryption for protecting sensitive files
using password-based cryptography.

## Features
- AES-256 encryption
- Secure password-based key derivation (PBKDF2)
- Supports any file type
- Fully offline
  
### Password policies

Passwords must be at least 12 characters by default; you can adjust the
`MIN_PASSWORD_LENGTH` constant in `secure_file_encryption/core.py` if needed.
Longer, high-entropy passwords are strongly recommended.

## Technologies
- Python
- Cryptography library

## How to Run
1. Install dependencies  
   ```bash
   pip install -r requirements.txt
   ```

2. Encrypt a file  
   ```bash
   python encrypt.py <path/to/file> [--password YOUR_PASS] [--output out.enc]
   ```
   - If you omit `--password` you'll be prompted securely.
   - `--output` defaults to `<file>.enc`.

3. Decrypt a file  
   ```bash
   python decrypt.py <path/to/file.enc> [--password YOUR_PASS] [--output out]
   ```
   - Output defaults to `<file>_decrypted`.

You can still run the scripts without arguments; they will prompt you for the
required data, but specifying them on the command line avoids confusion.

## Testing

Automated tests are provided using `pytest`.

```bash
pip install -r requirements.txt  # or pip install .[dev]
pytest
```

Tests cover the core encryption/decryption logic, password strength checks, and
basic CLI behaviour.

## Security
Uses SHA-256 hashing and 100,000 iterations for key derivation.

The iteration count can be customized through the API (and increased over
time) by passing the `iterations` argument to `encrypt_file`/`decrypt_file`.

## Packaging

The project can be installed as a standard Python package:

```bash
pip install .
```

This provides two console scripts: `sfe-encrypt` and `sfe-decrypt`, which are
aliases for the CLI functionality.

## License

This project is released under the MIT License. See [LICENSE](LICENSE) for
details.
▶️ How to Execute in VS Code
```bash
pip install -r requirements.txt
python encrypt.py /path/to/example.txt
python decrypt.py /path/to/example.txt.enc
```  
Answer the prompts or supply `--password`/`--output` flags as needed.