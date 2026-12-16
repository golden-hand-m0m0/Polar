import numpy as np
import matplotlib.pyplot as plt

plt.close("all")

EBN0_dB = np.linspace(0, 5.2, 14)

BER_SC_Max = [0.48160112,0.47613529,0.46409484,0.42974059,0.33876569,0.20953556,
0.07927894,0.02106695,0.00533054,0.00027336,0.00015063,0.00004872,0.00001155,0.00000008
]

BER_SCL_MAX = [



]

Aff3ctBER = [
    4.83e-01, 4.78e-01, 4.67e-01, 4.30e-01,
    3.42e-01, 1.95e-01, 8.47e-02, 2.18e-02,
    5.10e-03, 9.84e-04, 1.92e-04, 4.47e-05,
    1.03e-05, 1.88e-06,
]

blau = (0.00, 0.35, 0.70)
orange = (0.85, 0.33, 0.10)
gruen = (0.00, 0.55, 0.35)

fig, ax = plt.subplots(
    figsize=(9, 6),
    dpi=100,
    facecolor="white",
)

ax.semilogy(
    EBN0_dB, BER_SC_Max, "--o",
    linewidth=1.8,
    markersize=6,
    color=blau,
    markerfacecolor=blau,
    label="Nummerisch stabiler SC-Decoder",
)

"""ax.semilogy(
    EBN0_dB, JonathanBER, "--s",
    linewidth=1.8,
    markersize=6,
    color=orange,
    markerfacecolor="white",
    label="Jonathans SC-Decoder",
)"""

ax.semilogy(
    EBN0_dB, Aff3ctBER, "-.^",
    linewidth=1.8,
    markersize=6,
    color=gruen,
    markerfacecolor="white",
    label="AFF3CT",
)

ax.set_xlabel(r"$E_b/N_0$ [dB]")
ax.set_ylabel("Bitfehlerrate (BER)")

ax.set_xlim(-0.1, 5.3)
ax.set_ylim(1e-6, 1)

ax.set_xticks(np.arange(7) * 0.8)
ax.set_yticks(10.0 ** np.arange(-6, 1))

ax.tick_params(
    axis="both",
    which="both",
    labelsize=10,
    direction="out",
)

for spine in ax.spines.values():
    spine.set_linewidth(1)

ax.set_axisbelow(True)
ax.grid(True, which="major", axis="both", alpha=0.20)
ax.grid(True, which="minor", axis="y", alpha=0.08)


fig.suptitle("Vergleich der SC-Decoder", fontsize=12, y=0.97)
ax.set_title("N = 1024 und K = 717", fontsize=10, pad=12)

ax.legend(
    loc="lower left",
    frameon=False,
    fontsize=10,
)

fig.tight_layout(rect=(0, 0, 1, 1))

plt.savefig("mein_plot.pdf", bbox_inches="tight")
plt.show()

