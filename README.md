
# SecureFile

### File Encryption and Decryption Tool

Sclaria Cybersecurity Internship — Project 02

Developed by Reddy Prasad

## Project Overview

SecureFile is a locally hosted, password-based file
encryption and decryption application developed using
Python, Flask and AES-256-GCM authenticated encryption.

## Key Features

- AES-256-GCM encryption and decryption
- PBKDF2-HMAC-SHA256 key derivation
- Incorrect password and tampered data rejection
- SHA-256 data integrity verification
- Browser-based graphical interface
- SQLite activity history

## Testing Results

- Automated tests: 10/10 passed
- Test execution time: 1.414 seconds
- Manual encryption and decryption: Passed
- Data integrity verification: Passed
- Tamper detection: Passed
- Database activity logging: Verified

## Source Code

[Explore the application source code](SecureFile-Upload/)

[Read the full installation documentation](SecureFile-Upload/README.md)

## Getting Started

After cloning or downloading this repository:

    cd SecureFile-Upload
    python3 -m venv venv
    source venv/bin/activate
    python -m pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000 in your browser.

## Disclaimer

This project is intended for local educational use.
It has not undergone an independent security audit.

## Author

Reddy Prasad — Cybersecurity Intern
