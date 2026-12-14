import hashlib


def calculate_sha256(data: bytes) -> str:
    """Verinin SHA-256 hash değerini hesaplar."""
    return hashlib.sha256(data).hexdigest()


def compare_hashes(original: bytes, transformed: bytes) -> dict:
    """İki verinin SHA-256 hash değerlerini karşılaştırır."""

    original_hash = calculate_sha256(original)
    transformed_hash = calculate_sha256(transformed)

    return {
        "original_hash": original_hash,
        "transformed_hash": transformed_hash,
        "hashes_match": original_hash == transformed_hash
    }
