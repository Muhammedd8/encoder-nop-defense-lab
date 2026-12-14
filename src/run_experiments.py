import csv
from pathlib import Path

from src.encoder import encode_base64, encode_hex, encode_url
from src.hash_analyzer import calculate_sha256
from src.signature_detector import (
    raw_signature_scan,
    normalized_signature_scan
)
from src.nop_analysis import generate_nop_data, analyze_nop_data


def main():
    original = b"CYBERLAB TEST SIGNATURE 2026!"

    original_dir = Path("data/original")
    generated_dir = Path("data/generated")
    results_dir = Path("results")

    original_dir.mkdir(parents=True, exist_ok=True)
    generated_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)

    # Orijinal test dosyasını oluştur
    original_file = original_dir / "test_sample.txt"
    original_file.write_bytes(original)

    # Dönüştürülmüş verileri hazırla
    text = original.decode("utf-8")

    transformed_data = {
        "Base64": encode_base64(text).encode("ascii"),
        "Hex": encode_hex(text).encode("ascii"),
        "URL": encode_url(text).encode("ascii")
    }

    # Dönüştürülmüş dosyaları oluştur
    for name, data in transformed_data.items():
        file_path = generated_dir / f"{name.lower()}.txt"
        file_path.write_bytes(data)

    # Gerçek dosyaları okuyarak hash hesapla
    files = [("Original", original_file)]

    for name in transformed_data:
        files.append((
            name,
            generated_dir / f"{name.lower()}.txt"
        ))

    output_file = results_dir / "hash_results.csv"

    with output_file.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "data_type",
            "file_name",
            "size_bytes",
            "sha256",
            "raw_detection",
            "normalized_detection"
        ])

        for name, file_path in files:
            data = file_path.read_bytes()

            writer.writerow([
                name,
                file_path.name,
                len(data),
                calculate_sha256(data),
                raw_signature_scan(data),
                normalized_signature_scan(data)
            ])

            print(
                f"{name}: "
                f"RAW={raw_signature_scan(data)}, "
                f"NORMALIZED={normalized_signature_scan(data)}"
            )

    # NOP verisi analizi
    nop_data = generate_nop_data(100)
    print("\nNOP ANALYSIS:", analyze_nop_data(nop_data))

    print("\nHASH RESULTS:", output_file)
    print("Oluşturulan dosya sayısı:", len(files))


if __name__ == "__main__":
    main()
