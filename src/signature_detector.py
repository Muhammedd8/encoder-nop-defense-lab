import base64
import binascii
from urllib.parse import unquote_to_bytes


SIGNATURE = b"CYBERLAB TEST SIGNATURE 2026!"


def raw_signature_scan(data: bytes) -> bool:
    return SIGNATURE in data


def normalized_signature_scan(data: bytes) -> bool:
    if raw_signature_scan(data):
        return True

    # Base64 çözümleme
    try:
        decoded = base64.b64decode(data, validate=True)
        if raw_signature_scan(decoded):
            return True
    except (ValueError, binascii.Error):
        pass

    # Hex çözümleme
    try:
        decoded = binascii.unhexlify(data)
        if raw_signature_scan(decoded):
            return True
    except (ValueError, binascii.Error):
        pass

    # URL çözümleme
    try:
        decoded = unquote_to_bytes(data.decode("ascii"))
        if raw_signature_scan(decoded):
            return True
    except (UnicodeDecodeError, ValueError):
        pass

    return False
