
import unittest
from encryption.encrypt import encrypt_data


class TestEncryption(unittest.TestCase):

    def setUp(self):
        self.data = b"Sclaria Project 02 Test"
        self.password = "TestPassword123!"

    def test_encryption_output(self):
        encrypted = encrypt_data(self.data, self.password)

        self.assertIsInstance(encrypted, bytes)
        self.assertNotEqual(encrypted, self.data)

    def test_encryption_overhead(self):
        encrypted = encrypt_data(self.data, self.password)

        self.assertEqual(len(encrypted), len(self.data) + 44)

    def test_randomized_encryption(self):
        first = encrypt_data(self.data, self.password)
        second = encrypt_data(self.data, self.password)

        self.assertNotEqual(first, second)

    def test_empty_password_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_data(self.data, "")


if __name__ == "__main__":
    unittest.main()
