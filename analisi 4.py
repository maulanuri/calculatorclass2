# Jika perlu, install dulu:
# pip install pandas matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Baca data
file_path = "survei.csv"   # sesuaikan jika file ada di folder lain
df = pd.read_csv(file_path)

print("Kolom yang tersedia:")
print(df.columns)

# 2. Tentukan kolom kategorik yang ingin dibuat tabel frekuensi & persentase
cat_cols = [
    "1. Gender",
    "3. Education Level",
    "4. Employment Status",
    "5. Average Monthly Income",
    "6. How often did you use digital payment methods (e-wallet, mobile banking, QRIS, etc.) in the past week?",
    "8. What do you primarily use digital payments for?",
]

for col in cat_cols:
    print(f"\n=== Frequency & Percentage: {col} ===")

    # Hitung frekuensi dan persentase
    freq = df[col].value_counts(dropna=False)
    percent = df[col].value_counts(normalize=True, dropna=False) * 100

    freq_table = pd.DataFrame({
        "Category": freq.index,
        "Frequency": freq.values,
        "Percentage": percent.values.round(2)
    })

    # Tampilkan tabel di terminal
    print(freq_table.to_string(index=False))

    # 3. Plot bar chart frekuensi
    plt.figure(figsize=(8, 4))
    sns.barplot(x="Category", y="Frequency", data=freq_table, palette="viridis")
    plt.title(f"Frequency of {col}")
    plt.ylabel("Frequency")
    plt.xlabel("")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()
