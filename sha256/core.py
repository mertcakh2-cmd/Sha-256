
import hashlib
import hmac
from pathlib import Path
from typing import Union

PathLike = Union[str, Path]

def sha256_text(text: str) -> str:
    """Generate SHA-256 from UTF-8 text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def sha256_bytes(data: bytes) -> str:
    """Generate SHA-256 from bytes."""
    return hashlib.sha256(data).hexdigest()

def sha256_file(filename: PathLike) -> str:
    """Generate SHA-256 from a file using streaming."""
    digest = hashlib.sha256()

    with open(filename, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()

def verify_text(text: str, expected: str) -> bool:
    return hmac.compare_digest(
        sha256_text(text),
        expected.strip().lower()
    )

def verify_file(filename: PathLike, expected: str) -> bool:
    return hmac.compare_digest(
        sha256_file(filename),
        expected.strip().lower()
    )
