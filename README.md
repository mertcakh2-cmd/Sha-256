
# sha-256

A lightweight Python SHA-256 hashing and verification library.

## Installation

```bash
pip install sha-256
```

## Python usage

```python
from sha256 import sha256_text, sha256_file

print(sha256_text("Hello World"))
print(sha256_file("image.png"))
```

## Verification

```python
from sha256 import verify_text, verify_file

print(verify_text("Hello", "EXPECTED_HASH"))
print(verify_file("image.png", "EXPECTED_HASH"))
```

## CLI

```bash
sha256 text "Hello World"
sha256 file image.png
sha256 verify image.png --expected YOUR_HASH
```

## License

MIT
