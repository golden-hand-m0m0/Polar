import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import LogLocator, NullFormatter

ebn0_db = np.arange(14) * 0.4

ber = np.array([
    0.48281450, 0.47491911, 0.45872385, 0.41776430,
    0.32634589, 0.18593026, 0.07676709, 0.02443096,
    0.00447280, 0.00101534, 0.00016151, 0.00004658,
    0.00001060, 0.00000335
])

jonathan_ber = np.array([
    0.479349, 0.476126, 0.460729, 0.419285,
    0.332681, 0.194463, 0.07781, 0.0218008,
    0.00451841, 0.000895809, 0.000201513, 4.6e-05,
    9.31869e-06, 2.33194e-06
])

style = {
    "font.family": "sans-serif",
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.linewidth": 0.8,
    "axes.edgecolor": "0.35",
    "xtick.color": "0.25",
    "ytick.color": "0.25",
    "legend.fontsize": 10,
}

with plt.rc_context(style):
    fig, ax = plt.subplots(figsize=(8.5, 5.8), facecolor="white")
    fig.subplots_adjust(left=0.12, right=0.97, bottom=0.13, top=0.83)

    # Titel und Untertitel
    fig.suptitle(
        "Vergleich der SC-Decoder",
        x=0.545, y=0.96,
        fontsize=16, fontweight="semibold"
    )
    ax.set_title(
        r"Polarcode · $N = 1024$, $K = 717$",
        fontsize=11, color="0.4", pad=18
    )

    ax.semilogy(
        ebn0_db, ber,
        color="#0072B2", linestyle="-", linewidth=2,
        marker="o", markersize=6,
        markerfacecolor="#0072B2",
        markeredgecolor="white", markeredgewidth=0.7,
        label="Mein SC-Decoder", zorder=3
    )

    ax.semilogy(
        ebn0_db, jonathan_ber,
        color="#D55E00", linestyle="--", linewidth=1.8,
        marker="s", markersize=5.5,
        markerfacecolor="white",
        markeredgecolor="#D55E00", markeredgewidth=1.2,
        label="Jonathans SC-Decoder", zorder=3
    )

    ax.set_xlabel(r"$E_B/N_0$ [dB]", labelpad=10)
    ax.set_ylabel("Bitfehlerrate (BER)", labelpad=10)

    # Etwas Rand, damit die Marker nicht abgeschnitten werden
    ax.set_xlim(-0.1, 5.3)
    ax.set_ylim(1e-6, 1)
    ax.set_xticks(ebn0_db)
    ax.set_xticklabels([f"{x:.1f}" for x in ebn0_db])

    ax.yaxis.set_major_locator(LogLocator(base=10, numticks=7))
    ax.yaxis.set_minor_locator(
        LogLocator(base=10, subs=np.arange(2, 10), numticks=100)
    )
    ax.yaxis.set_minor_formatter(NullFormatter())

    ax.set_axisbelow(True)
    ax.grid(which="major", color="0.85", linewidth=0.7)
    ax.grid(which="minor", axis="y", color="0.93", linewidth=0.5)

    ax.tick_params(which="both", direction="out")
    ax.tick_params(which="major", length=4)
    ax.tick_params(which="minor", length=2, color="0.6")

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.legend(
        loc="lower left",
        frameon=True,
        facecolor="white",
        edgecolor="none",
        framealpha=0.95,
        borderpad=0.8,
        labelspacing=0.7,
        handlelength=3
    )

    # PNG für Präsentationen, PDF für Berichte
    fig.savefig("BER_Vergleich.png", dpi=300, bbox_inches="tight")

    plt.show()