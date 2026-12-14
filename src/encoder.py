import base64
import binascii
from urllib.parse import quote, unquote


def encode_base64(data: str) -> str:
    """Metni Base64 formatına dönüştürür."""
    encoded = base64.b64encode(data.encode("utf-8"))
    return encoded.decode("ascii")


def decode_base64(data: str) -> str:
    """Base64 verisini orijinal metne dönüştürür."""
    decoded = base64.b64decode(data, validate=True)
    return decoded.decode("utf-8")


def encode_hex(data: str) -> str:
    """Metni Hex formatına dönüştürür."""
    return binascii.hexlify(data.encode("utf-8")).decode("ascii")


def decode_hex(data: str) -> str:
    """Hex verisini orijinal metne dönüştürür."""
    return binascii.unhexlify(data).decode("utf-8")


def encode_url(data: str) -> str:
    """Metni URL Encoding formatına dönüştürür."""
    return quote(data, safe="")


def decode_url(data: str) -> str:
    """URL Encoding verisini çözer."""
    return unquote(data, encoding="utf-8", errors="strict")
