
import unittest
from encryption.encrypt import encrypt_data
from encryption.decrypt import decrypt_data


class TestDecryption(unittest.TestCase):

    def setUp(self):
        self.data = b"Sclaria Project 02 Test"
        self.password = "TestPassword123!"
        self.encrypted = encrypt_data(
            self.data, self.password
        )

    def test_correct_password(self):
        decrypted = decrypt_data(
            self.encrypted, self.password
        )

        self.assertEqual(decrypted, self.data)

    def test_wrong_password(self):
        with self.assertRaises(ValueError):
            decrypt_data(self.encrypted, "WrongPassword")

    def test_tampered_data(self):
        modified = bytearray(self.encrypted)
        modified[-1] ^= 1

        with self.assertRaises(ValueError):
            decrypt_data(bytes(modified), self.password)

    def test_truncated_data(self):
        with self.assertRaises(ValueError):
            decrypt_data(b"invalid", self.password)

    def test_empty_password(self):
        with self.assertRaises(ValueError):
            decrypt_data(self.encrypted, "")

    def test_binary_data(self):
        original = bytes(range(256))
        encrypted = encrypt_data(original, self.password)
        decrypted = decrypt_data(encrypted, self.password)

        self.assertEqual(original, decrypted)


if __name__ == "__main__":
    unittest.main()
