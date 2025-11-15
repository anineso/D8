import pandas as pd
import matplotlib.pyplot as plt

# Bytt mellom disse to filene om du vil:
# csv_fil = "endeligbandD8.csv"
csv_fil = "PRØV1D8.csv"

# Hopper over de 25 første linjene, så linje 26 blir header
df = pd.read_csv(csv_fil, skiprows=25)

# Sjekk gjerne én gang:
# print(df.columns)

# Frekvens og demping til UTGANG (Channel 2)
f = df["Frequency (Hz)"]
mag = df["Channel 2 Magnitude (dB)"]

# Resonansfrekvens
f0 = 3880

plt.figure(figsize=(12, 6))

# Amplituderespons
plt.plot(f, mag, label="v_o", linewidth=1.5)

# Rød stiplet linje ved f0
plt.axvline(f0, color="red", linestyle="--", linewidth=1.3)

# 0 dB referanselinje
plt.axhline(0, color="#E69F00", linewidth=2)

plt.title("Plott av amplituderespons")
plt.xlabel("frekvens [Hz]")
plt.ylabel("demping [dB]")
plt.grid(True, which="both", linestyle="--", linewidth=0.4, alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()
