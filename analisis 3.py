# Jika perlu, install dulu di terminal:
# pip install pandas matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Baca data
file_path = "survei.csv"   # sesuaikan jika file ada di folder lain
df = pd.read_csv(file_path)

print("Kolom yang tersedia:")
print(df.columns)

# ==========================
# BAGIAN 1: MIN, MAX, STD + PLOT
# ==========================

# Tentukan kolom numerik yang ingin dianalisis
numeric_cols = [
    "2. Age (numeric)",
    # tambahkan kolom skala Likert yang sudah dikonversi menjadi angka (1–5), misalnya:
    # "10. Digital payment methods make daily transactions easier for me.",
]

for col in numeric_cols:
    seri = df[col].dropna()

    min_val = seri.min()
    max_val = seri.max()
    std_val = seri.std()

    print(f"\n=== {col} ===")
    print(f"Minimum           : {min_val}")
    print(f"Maximum           : {max_val}")
    print(f"Standard deviation: {std_val}")

    # Siapkan data ringkas untuk plot
    stats = pd.DataFrame({
        "Statistic": ["Minimum", "Maximum", "Std Dev"],
        "Value": [min_val, max_val, std_val]
    })

    # Plot bar chart min, max, std dev
    plt.figure(figsize=(6, 4))
    sns.barplot(x="Statistic", y="Value", data=stats, palette="magma")
    plt.title(f"Min, Max, Std Dev for {col}")
    plt.ylabel("Value")
    plt.xlabel("")
    plt.tight_layout()
    plt.show()

# ==========================================
# BAGIAN 2: FREQUENCY & PERCENTAGE TABLES
# ==========================================

# Tentukan kolom kategorik untuk tabel frekuensi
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

    freq = df[col].value_counts(dropna=False)
    percent = df[col].value_counts(normalize=True, dropna=False) * 100

    freq_table = pd.DataFrame({
        "Category": freq.index,
        "Frequency": freq.values,
        "Percentage": percent.values.round(2)
    })

    print(freq_table.to_string(index=False))
