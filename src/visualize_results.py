import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def main():
    # Deney sonuçlarını oku
    df = pd.read_csv("results/hash_results.csv")

    output_dir = Path("results/figures")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Grafik 1: Dosya boyutları
    plt.figure(figsize=(9, 5))
    plt.bar(df["data_type"], df["size_bytes"])

    plt.title("File Size Comparison")
    plt.xlabel("Data Type")
    plt.ylabel("Size (Bytes)")

    plt.tight_layout()
    plt.savefig(output_dir / "file_sizes.png", dpi=300)
    plt.close()

    # Boolean değerleri sayısal değerlere dönüştür
    detection = df.set_index("data_type")[
        ["raw_detection", "normalized_detection"]
    ].replace({
        True: 1,
        False: 0,
        "True": 1,
        "False": 0
    }).astype(int)

    # Grafik 2: İmza tespit karşılaştırması
    detection.plot(kind="bar", figsize=(9, 5))

    plt.title("Signature Detection Comparison")
    plt.xlabel("Data Type")
    plt.ylabel("Detection Result")
    plt.ylim(0, 1.2)
    plt.xticks(rotation=0)

    plt.tight_layout()
    plt.savefig(output_dir / "detection_results.png", dpi=300)
    plt.close()

    print("Grafikler oluşturuldu:")
    print(output_dir / "file_sizes.png")
    print(output_dir / "detection_results.png")


if __name__ == "__main__":
    main()
