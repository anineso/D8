import pandas as pd
import matplotlib.pyplot as plt

csv_fil = "specferdigd8.csv"

# Les WaveForms-CSV: ignorer '#' linjer
df = pd.read_csv(csv_fil, comment='#')

print("Kolonner i fila:", df.columns.tolist())

# Frekvens, v_in og v_o
f   = df.iloc[:, 0]
vin = df.iloc[:, 1]
vo  = df.iloc[:, 2]

plt.figure(figsize=(12, 7))

plt.plot(f, vin, linewidth=0.8, color="#E69F00", label="v_in")
plt.plot(f, vo,  linewidth=0.8, color="blue",     label="v_o")

plt.title("Spektrumanalyse")
plt.xlabel("Frekvens (Hz)")
plt.ylabel("Amplitude (dBV)")

plt.xlim(0, 5000)

# --- ZOOM UT HER ---
plt.ylim(-120, 20)   # <- endre dette hvis du vil zoome enda mer

plt.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.7)
plt.legend()

plt.tight_layout()
plt.show()
