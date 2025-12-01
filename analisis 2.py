# Jika perlu, install dulu di terminal:
# pip install pandas matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Baca data
file_path = "survei.csv"   # sesuaikan path jika file di folder lain
df = pd.read_csv(file_path)

print("Kolom yang tersedia:")
print(df.columns)

# 2. Tentukan kolom numerik yang ingin dianalisis
# Contoh: umur (Age) dan beberapa item skala Likert (yang sudah diubah ke angka 1–5)
numeric_cols = [
    "2. Age (numeric)",
    # tambahkan kolom lain di sini, misalnya:
    # "10. Digital payment methods make daily transactions easier for me.",
]

# 3. Hitung mean, median, dan mode lalu plot
for col in numeric_cols:
    seri = df[col].dropna()

    mean_val = seri.mean()
    median_val = seri.median()
    mode_val = seri.mode()

    print(f"\n=== {col} ===")
    print(f"Mean   : {mean_val}")
    print(f"Median : {median_val}")
    print(f"Mode   : {list(mode_val.values)}")

    # Siapkan data ringkas untuk plot
    stats = pd.DataFrame({
        "Statistic": ["Mean", "Median"] + [f"Mode {i+1}" for i in range(len(mode_val))],
        "Value": [mean_val, median_val] + list(mode_val.values)
    })

    # Plot bar chart mean, median, mode
    plt.figure(figsize=(6, 4))
    sns.barplot(x="Statistic", y="Value", data=stats, palette="viridis")
    plt.title(f"Mean, Median, Mode for {col}")
    plt.ylabel("Value")
    plt.xlabel("")
    plt.tight_layout()
    plt.show()
