import hashlib


def generate_nop_data(count: int) -> bytes:
    """Belirtilen sayıda 0x90 baytından oluşan güvenli veri üretir."""
    if count < 0:
        raise ValueError("Count negatif olamaz.")

    return b"\x90" * count


def analyze_nop_data(data: bytes) -> dict:
    """NOP benzeri bayt dizisini yalnızca veri olarak analiz eder."""

    return {
        "byte_count": len(data),
        "nop_byte_count": data.count(b"\x90"),
        "sha256": hashlib.sha256(data).hexdigest()
    }
