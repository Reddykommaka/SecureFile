from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
from encryption.encrypt import derive_key


def decrypt_data(encrypted_data, password):
    """Decrypt authenticated sample data."""

    if not password:
        raise ValueError("Password cannot be empty")

    if len(encrypted_data) < 44:
        raise ValueError("Invalid encrypted data")

    salt = encrypted_data[:16]
    nonce = encrypted_data[16:28]
    ciphertext = encrypted_data[28:]

    key = derive_key(password, salt)
    aes = AESGCM(key)

    try:
        return aes.decrypt(nonce, ciphertext, None)

    except InvalidTag:
        raise ValueError(
            "Incorrect password or corrupted data"
        ) from None
