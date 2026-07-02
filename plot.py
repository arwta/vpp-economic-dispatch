import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from solve import solve
from data import HOURS, COST

def plot_all(results):

    hours = list(HOURS)

    solar    = results["solar"]
    wind     = results["wind"]
    diesel   = results["diesel"]
    charge   = results["charge"]
    discharge= results["discharge"]
    soc      = results["soc"]
    load     = results["load"]

    # ──────────────────────────────────────────
    # FIGURE SETUP — 2x2 grid of plots
    # ──────────────────────────────────────────
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.suptitle("VPP Economic Dispatch — 24 Hour Results", fontsize=14, fontweight="bold")

    # ──────────────────────────────────────────
    # PLOT 1 — Dispatch Stack (top left)
    # ──────────────────────────────────────────
    ax1 = axes[0, 0]

    ax1.stackplot(
        hours,
        solar, wind, diesel, discharge,
        labels=["Solar", "Wind", "Diesel", "Battery Discharge"],
        colors=["#f4d03f", "#5dade2", "#e74c3c", "#2ecc71"],
        alpha=0.85
    )
    ax1.plot(hours, load, color="black", linewidth=2, linestyle="--", label="Load Demand")
    ax1.set_title("Generation Dispatch Stack")
    ax1.set_xlabel("Hour")
    ax1.set_ylabel("Power (kW)")
    ax1.legend(loc="upper left", fontsize=8)
    ax1.set_xlim(0, 23)
    ax1.grid(True, alpha=0.3)

    # ──────────────────────────────────────────
    # PLOT 2 — Battery SOC (top right)
    # ──────────────────────────────────────────
    ax2 = axes[0, 1]

    ax2.plot(hours, soc, color="#8e44ad", linewidth=2, marker="o", markersize=4, label="SOC (kWh)")
    ax2.axhline(y=10, color="red",  linestyle="--", linewidth=1, label="Min SOC (10 kWh)")
    ax2.axhline(y=95, color="green",linestyle="--", linewidth=1, label="Max SOC (95 kWh)")
    ax2.fill_between(hours, soc, alpha=0.2, color="#8e44ad")
    ax2.set_title("Battery State of Charge")
    ax2.set_xlabel("Hour")
    ax2.set_ylabel("SOC (kWh)")
    ax2.legend(fontsize=8)
    ax2.set_xlim(0, 23)
    ax2.grid(True, alpha=0.3)

    # ──────────────────────────────────────────
    # PLOT 3 — Load vs Total Supply (bottom left)
    # ──────────────────────────────────────────
    ax3 = axes[1, 0]

    total_supply = [solar[h] + wind[h] + diesel[h] + discharge[h] - charge[h] for h in hours]

    ax3.plot(hours, load,         color="black",   linewidth=2, label="Load Demand",  linestyle="--")
    ax3.plot(hours, total_supply, color="#e67e22", linewidth=2, label="Total Supply",  linestyle="-")
    ax3.set_title("Load vs Total Supply (Power Balance Check)")
    ax3.set_xlabel("Hour")
    ax3.set_ylabel("Power (kW)")
    ax3.legend(fontsize=8)
    ax3.set_xlim(0, 23)
    ax3.grid(True, alpha=0.3)

    # ──────────────────────────────────────────
    # PLOT 4 — Hourly Diesel Cost (bottom right)
    # ──────────────────────────────────────────
    ax4 = axes[1, 1]

    diesel_cost = [diesel[h] * COST["diesel_per_kwh"] for h in hours]
    colors      = ["#e74c3c" if d > 0 else "#95a5a6" for d in diesel_cost]

    ax4.bar(hours, diesel_cost, color=colors, edgecolor="white", linewidth=0.5)
    ax4.set_title("Hourly Diesel Cost (₹)")
    ax4.set_xlabel("Hour")
    ax4.set_ylabel("Cost (₹)")
    ax4.set_xlim(-0.5, 23.5)
    ax4.grid(True, alpha=0.3, axis="y")

    # Total cost annotation
    ax4.annotate(
        f"Total Cost: ₹{results['total_cost']:.2f}",
        xy=(0.98, 0.95), xycoords="axes fraction",
        ha="right", va="top",
        fontsize=9, color="darkred",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", edgecolor="gray")
    )

    # ──────────────────────────────────────────
    # SAVE AND SHOW
    # ──────────────────────────────────────────
    plt.tight_layout()
    plt.savefig("vpp_results.png", dpi=150, bbox_inches="tight")
    print("\nPlot saved as vpp_results.png")
    plt.show()


if __name__ == "__main__":
    results = solve()
    if results:
        plot_all(results)
