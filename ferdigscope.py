import pandas as pd
import matplotlib.pyplot as plt

csv_fil = "scopeferdigd8.csv"

# Data starter på linje 16 → skiprows = 15
df = pd.read_csv(csv_fil, skiprows=15)

# Hvis du vil se kolonnenavnene én gang:
print("Kolonner i fila:", df.columns.tolist())

# Bruk første kolonne som tid, siste som utgang v_o
t = df.iloc[:, 0]      # første kolonne
v = df.iloc[:, -1]     # siste kolonne (typisk Channel 2 (V))

plt.figure(figsize=(12, 6))
plt.plot(t, v, linewidth=0.8, label="Hvitt støy etter båndpassfilter")

plt.title("Plott av hvitt støy etter båndpassfilter")
plt.xlabel("Tid [s]")
plt.ylabel("Spenning [V]")
plt.ylim(-3, 3)
plt.grid(True, which="both", linestyle="--", linewidth=0.5)
plt.legend()

plt.tight_layout()
plt.show()
