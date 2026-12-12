import tempfile
import unittest

from sha256 import (
    sha256_text,
    sha256_file,
    verify_text,
    verify_file,
)

class TestSHA256(unittest.TestCase):

    def test_text(self):
        self.assertEqual(
            sha256_text("abc"),
            "ba7816bf8f01cfea414140de5dae2223"
            "b00361a396177a9cb410ff61f20015ad"
        )

    def test_verify_text(self):
        digest = sha256_text("hello")
        self.assertTrue(verify_text("hello", digest))
        self.assertFalse(verify_text("wrong", digest))

    def test_file(self):
        with tempfile.NamedTemporaryFile() as file:
            file.write(b"abc")
            file.flush()

            digest = sha256_file(file.name)
            self.assertTrue(verify_file(file.name, digest))

if __name__ == "__main__":
    unittest.main()
