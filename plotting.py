import numpy as np
import matplotlib.pyplot as plt

EBN0_dB = np.arange(14) * 0.4

BER = [
    0.48281450, 0.47491911, 0.45872385, 0.41776430,
    0.32634589, 0.18593026, 0.07676709, 0.02443096,
    0.00447280, 0.00101534, 0.00016151, 0.00004658,
    0.00001060, 0.00000335
]

JonathanBER = [
    0.479349, 0.476126, 0.460729, 0.419285,
    0.332681, 0.194463, 0.07781, 0.0218008,
    0.00451841, 0.000895809, 0.000201513, 4.6e-05,
    9.31869e-06, 2.33194e-06
]

blau = (0.00, 0.35, 0.70)
orange = (0.85, 0.33, 0.10)

plt.rcParams.update({"font.size": 10})

fig, ax = plt.subplots(figsize=(8.5, 5.5), facecolor="white")

ax.semilogy(
    EBN0_dB, BER, "-o",
    linewidth=1.8,
    markersize=6,
    color=blau,
    markerfacecolor=blau,
    label="Mein SC-Decoder"
)

ax.semilogy(
    EBN0_dB, JonathanBER, "--s",
    linewidth=1.8,
    markersize=6,
    color=orange,
    markerfacecolor="white",
    label="Jonathans SC-Decoder"
)

ax.set_xlabel(r"$E_b/N_0$ [dB]")
ax.set_ylabel("Bitfehlerrate (BER)")

ax.set_xlim(0, 5.2)
ax.set_ylim(1e-6, 1)
ax.set_xticks(np.arange(7) * 0.8)
ax.set_yticks(10.0 ** np.arange(-6, 1))

ax.tick_params(which="both", direction="out")

for spine in ax.spines.values():
    spine.set_linewidth(1)

ax.set_axisbelow(True)
ax.grid(which="major", alpha=0.20)
ax.grid(which="minor", axis="y", alpha=0.08)

# Haupttitel und Untertitel mit Abstand zum Plot
ax.set_title("Vergleich der SC-Decoder", fontsize=12, pad=38)
ax.text(
    0.5, 1.035,
    "N = 1024 und K = 717",
    transform=ax.transAxes,
    ha="center",
    va="bottom",
    fontsize=10
)

ax.legend(loc="lower left", frameon=False)

fig.tight_layout()

# Vor plt.show() speichern
fig.savefig(
    "BER_Vergleich.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()