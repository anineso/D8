import pandas as pd
import matplotlib.pyplot as plt

# Navnet på CSV-filen din i samme mappe
csv_fil = "scopeWHITE.csv"

# Hopper over de 9 første linjene fordi data starter på linje 11
df = pd.read_csv(csv_fil, skiprows=9)

t = df["Time (s)"]
v = df["Channel 1 (V)"]

plt.figure(figsize=(14, 6))

plt.plot(t, v, label="v_in / Hvitt støy", linewidth=0.8)
plt.fill_between(t, v, alpha=0.3)

plt.title("Plott av hvitt støy")
plt.xlabel("Tid [s]")
plt.ylabel("Spenning [V]")
plt.grid(True, linestyle="--", linewidth=0.5)
plt.legend()

plt.tight_layout()
plt.show()
