from src.encoder import (
    encode_base64,
    decode_base64,
    encode_hex,
    decode_hex,
    encode_url,
    decode_url
)

from src.hash_analyzer import (
    calculate_sha256,
    compare_hashes
)

from src.signature_detector import (
    raw_signature_scan,
    normalized_signature_scan
)

from src.nop_analysis import (
    generate_nop_data,
    analyze_nop_data
)


def test_base64_round_trip():
    text = "CYBERLAB_TEST_SIGNATURE_2026"
    assert decode_base64(encode_base64(text)) == text


def test_hex_round_trip():
    text = "CYBERLAB_TEST_SIGNATURE_2026"
    assert decode_hex(encode_hex(text)) == text


def test_url_round_trip():
    text = "Cyber Lab Test 2026!"
    assert decode_url(encode_url(text)) == text


def test_sha256():
    data = b"CYBERLAB_TEST_SIGNATURE_2026"
    assert calculate_sha256(data) == calculate_sha256(data)


def test_hash_comparison():
    result = compare_hashes(b"original", b"encoded")
    assert result["hashes_match"] is False


def test_signature_detection():
    original = b"CYBERLAB TEST SIGNATURE 2026!"

    encoded_base64 = encode_base64(original.decode()).encode()
    encoded_hex = encode_hex(original.decode()).encode()
    encoded_url = encode_url(original.decode()).encode()

    assert raw_signature_scan(original) is True

    assert raw_signature_scan(encoded_base64) is False
    assert raw_signature_scan(encoded_hex) is False
    assert raw_signature_scan(encoded_url) is False

    assert normalized_signature_scan(encoded_base64) is True
    assert normalized_signature_scan(encoded_hex) is True
    assert normalized_signature_scan(encoded_url) is True


def test_nop_analysis():
    data = generate_nop_data(100)
    result = analyze_nop_data(data)

    assert result["byte_count"] == 100
    assert result["nop_byte_count"] == 100
    assert len(result["sha256"]) == 64
