import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. Load Dataset
# -----------------------------
# Ganti 'data.csv' dengan nama file kamu (misal: survei.csv)
df = pd.read_csv("survei.csv")

# -----------------------------
# 2. Statistik Deskriptif
# -----------------------------
print("\n=== STATISTIK DESKRIPTIF ===")
print("Mean:\n", df.mean(numeric_only=True))
print("\nMedian:\n", df.median(numeric_only=True))
print("\nMode:\n", df.mode(numeric_only=True).iloc[0])
print("\nMinimum:\n", df.min(numeric_only=True))
print("\nMaximum:\n", df.max(numeric_only=True))
print("\nStandard Deviation:\n", df.std(numeric_only=True))

# -----------------------------
# 3. Tabel Frekuensi & Persentase
# -----------------------------
print("\n=== FREKUENSI & PERSENTASE ===")

for col in df.columns:
    if df[col].dtype == 'object':  # kategori
        print(f"\nKolom: {col}")
        freq = df[col].value_counts()
        percent = df[col].value_counts(normalize=True) * 100
        
        print("Frekuensi:\n", freq)
        print("Persentase (%):\n", percent)

# -----------------------------
# 4. Histogram & Boxplot (otomatis untuk kolom numerik)
# -----------------------------
numeric_cols = df.select_dtypes(include='number').columns

for col in numeric_cols:
    plt.figure(figsize=(10,4))

    # Histogram
    plt.subplot(1,2,1)
    sns.histplot(df[col], kde=True)
    plt.title(f"Histogram - {col}")

    # Boxplot
    plt.subplot(1,2,2)
    sns.boxplot(x=df[col])
    plt.title(f"Boxplot - {col}")

    plt.tight_layout()
    plt.show()
