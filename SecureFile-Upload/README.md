
# SecureFile — File Encryption and Decryption Tool

Sclaria Cybersecurity Internship — Project 02

Developed by Reddy Prasad

## Overview

SecureFile is a locally hosted web application that
provides password-based file encryption and decryption
using AES-256-GCM authenticated encryption.

The project demonstrates practical cryptography, secure
file handling, data integrity verification, web
development, database integration and automated testing.

## Features

- AES-256-GCM authenticated encryption
- Password-based file decryption
- PBKDF2-HMAC-SHA256 key derivation
- 600,000 PBKDF2 iterations
- Random salt and nonce generation
- Incorrect password rejection
- Tampered data detection
- Browser-based file upload and download
- SQLite activity history
- Responsive web interface
- Automated unit tests

## Technology Stack

- Python
- Flask
- Cryptography
- SQLite
- HTML and CSS
- Jinja2
- Kali Linux
- VMware

## Project Structure

    file-encryption-tool/
    ├── app.py
    ├── encryption/
    │   ├── __init__.py
    │   ├── encrypt.py
    │   └── decrypt.py
    ├── database/
    │   ├── __init__.py
    │   └── models.py
    ├── templates/
    │   └── index.html
    ├── tests/
    │   ├── test_encryption.py
    │   └── test_decryption.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Installation

From the downloaded project directory, create and
activate a Python virtual environment.

    python3 -m venv venv
    source venv/bin/activate
    python -m pip install -r requirements.txt

## Running the Application

    python app.py

Open the following address in a browser:

    http://127.0.0.1:5000

The SQLite activity database is initialized automatically.

## Usage

### Encryption

1. Select a file.
2. Enter a strong password.
3. Click Encrypt & Download.
4. Save the resulting .enc file.

### Decryption

1. Select the encrypted .enc file.
2. Enter the original password.
3. Click Decrypt & Download.
4. Save the restored file.

## Encrypted File Format

- Salt: 16 bytes
- Nonce: 12 bytes
- Ciphertext: variable length
- Authentication tag: 16 bytes

Total encryption overhead: 44 bytes.

## Security Considerations

The application uses authenticated encryption to protect
file contents and detect modifications.

The activity database records operation type, filename,
input file size, status and timestamp. Passwords and
encryption keys are not deliberately stored in the database.

The application processes one user-selected file per request
and preserves the original file.

## Automated Testing

Run the test suite using:

    python -m unittest discover -s tests -v

Verified results on 21 December 2026:

- Total automated tests: 10
- Passed: 10
- Failed: 0
- Execution time: 1.414 seconds

Manual browser testing also verified file encryption,
decryption, SHA-256 integrity comparison, incorrect
password rejection, tamper detection and activity logging.

## Limitations

- Intended for local educational use.
- Maximum HTTP request size is 16 MiB.
- Activity history contains filename metadata.
- No password recovery mechanism is implemented.
- Not independently security-audited.
- Flask's development server is not intended for
  public production deployment.

## Future Scope

- Streaming encryption for large files
- Improved error handling and interface feedback
- Password strength assessment
- Versioned encrypted file format
- Additional integration and security tests

## Author

Reddy Prasad

Cybersecurity Intern — Sclaria
