"""Generate 4 illustrative data-analysis visualizations for the
EV Charging vs. Gasoline: Cost, Time, and Convenience project.

All figures are based on clearly stated illustrative assumptions so the
charts can be reviewed before real bills, receipts, and logs are collected.
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parent.parent / "images"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Colorblind-friendly editorial palette
# ---------------------------------------------------------------------------
BG = "#FFFFFF"
PANEL_BG = "#F8FAFC"
TEXT_DARK = "#0F172A"
TEXT_MUTED = "#475569"
TEXT_LIGHT = "#64748B"
GRID = "#E2E8F0"
BORDER = "#CBD5E1"

C_OFFPEAK = "#0D9488"   # Teal (best EV cost)
C_PEAK = "#3B82F6"      # Blue (home peak EV)
C_MIXED = "#0284C7"     # Sky blue (mixed charging)
C_PUBLIC = "#F59E0B"    # Amber (public DC fast)
C_HYBRID = "#6366F1"    # Indigo (hybrid)
C_GAS = "#EF4444"       # Coral red (gasoline ICE)
C_WAIT = "#FDBA74"      # Soft orange (queue / overhead)
C_IDLE = "#CCFBF1"      # Very light teal (overnight unattended)

# ---------------------------------------------------------------------------
# Shared illustrative assumptions (100% consistent across all 4 charts)
# ---------------------------------------------------------------------------
KM_PER_MONTH = 1200
EV_KWH_PER_KM = 0.17          # Wall-to-wheel (~5.9 km/kWh, incl. ~10% losses)
HYBRID_L_PER_100KM = 4.8      # ~20.8 km/L
GAS_L_PER_100KM = 7.5         # ~13.3 km/L

RATE_OFFPEAK = 0.12           # $/kWh
RATE_PEAK = 0.28              # $/kWh
RATE_PUBLIC_DC = 0.45         # $/kWh
PRICE_GAS = 1.20              # $/L

COST_KM_OFFPEAK = EV_KWH_PER_KM * RATE_OFFPEAK          # 0.0204
COST_KM_PEAK = EV_KWH_PER_KM * RATE_PEAK                # 0.0476
COST_KM_HYBRID = (HYBRID_L_PER_100KM / 100) * PRICE_GAS # 0.0576
COST_KM_PUBLIC = EV_KWH_PER_KM * RATE_PUBLIC_DC         # 0.0765
COST_KM_GAS = (GAS_L_PER_100KM / 100) * PRICE_GAS       # 0.0900
COST_KM_MIXED = 0.70 * COST_KM_OFFPEAK + 0.30 * COST_KM_PUBLIC  # 0.03723

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "axes.facecolor": BG,
    "figure.facecolor": BG,
    "text.color": TEXT_DARK,
    "axes.labelcolor": TEXT_DARK,
    "xtick.color": TEXT_MUTED,
    "ytick.color": TEXT_DARK,
    "axes.edgecolor": BORDER,
    "figure.dpi": 200,
    "text.parse_math": False,
})


def add_footer(fig, text):
    fig.text(
        0.04, 0.024,
        text,
        fontsize=7.3,
        color=TEXT_LIGHT,
        ha="left",
        va="bottom",
    )
    # Subtle "ILLUSTRATIVE SAMPLE DATA" pill badge in bottom-right
    fig.text(
        0.96, 0.024,
        "ILLUSTRATIVE SAMPLE DATA",
        fontsize=7.1,
        fontweight="bold",
        color="#92400E",
        ha="right",
        va="bottom",
        bbox=dict(
            boxstyle="round,pad=0.34",
            facecolor="#FEF3C7",
            edgecolor="#FCD34D",
            linewidth=0.8,
        ),
    )


def style_clean_ax(ax, grid_axis="x"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid_axis == "x":
        ax.spines["left"].set_color(BORDER)
        ax.spines["bottom"].set_color(BORDER)
        ax.xaxis.grid(True, color=GRID, linewidth=0.8, linestyle="-")
        ax.yaxis.grid(False)
    elif grid_axis == "y":
        ax.spines["left"].set_color(BORDER)
        ax.spines["bottom"].set_color(BORDER)
        ax.yaxis.grid(True, color=GRID, linewidth=0.8, linestyle="-")
        ax.xaxis.grid(False)
    else:
        ax.grid(False)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------
# Chart 1: Energy Cost per Kilometer (EV vs. Hybrid vs. Gasoline)
# ---------------------------------------------------------------------------
def make_chart_1():
    labels = [
        "EV — Home Off-Peak\n($0.12 / kWh)",
        "EV — Home Peak\n($0.28 / kWh)",
        "Hybrid — Gasoline\n(4.8 L / 100 km)",
        "EV — Public DC Fast\n($0.45 / kWh)",
        "Gasoline Car (ICE)\n(7.5 L / 100 km)",
    ]
    values = [
        COST_KM_OFFPEAK,
        COST_KM_PEAK,
        COST_KM_HYBRID,
        COST_KM_PUBLIC,
        COST_KM_GAS,
    ]
    colors = [C_OFFPEAK, C_PEAK, C_HYBRID, C_PUBLIC, C_GAS]

    fig, ax = plt.subplots(figsize=(11.2, 5.9))
    fig.subplots_adjust(left=0.22, right=0.95, top=0.79, bottom=0.17)

    y = np.arange(len(labels))[::-1]
    ax.barh(y, values, height=0.58, color=colors, edgecolor="none", zorder=3)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.6, fontweight="medium")
    ax.set_xlim(0, 0.174)
    ax.set_xticks(np.arange(0, 0.121, 0.02))
    ax.set_xticklabels([f"${v:.2f}" for v in np.arange(0, 0.121, 0.02)], fontsize=9)
    ax.set_xlabel("Standardized Energy Cost per Kilometer (USD / km)", fontsize=9.6, labelpad=8, fontweight="medium")
    ax.tick_params(axis="y", length=0, pad=8)
    style_clean_ax(ax, grid_axis="x")

    # Direct value labels: $/km, $/month, % vs. Gasoline
    for yi, val in zip(y, values):
        monthly = val * KM_PER_MONTH
        pct = ((val - COST_KM_GAS) / COST_KM_GAS) * 100
        pct_str = "baseline" if abs(pct) < 0.1 else f"{pct:+.0f}% vs. gas"
        ax.text(
            val + 0.0024, yi,
            f"${val:.3f}/km  (${monthly:,.0f}/mo · {pct_str})",
            va="center", ha="left",
            fontsize=8.6, fontweight="semibold", color=TEXT_DARK,
        )

    # Clean right-side bracket comparing Home Off-Peak (y[0]) vs. Public DC Fast (y[3])
    ratio = COST_KM_PUBLIC / COST_KM_OFFPEAK
    bx = 0.134
    ax.plot([bx - 0.0025, bx, bx, bx - 0.0025], [y[0], y[0], y[3], y[3]], color="#D97706", lw=1.4, zorder=4)
    ax.text(
        bx + 0.004, (y[0] + y[3]) / 2,
        f"Public DC is\n{ratio:.1f}× the cost\nof overnight\nhome charging\n(+${(COST_KM_PUBLIC - COST_KM_OFFPEAK)*KM_PER_MONTH:.0f}/mo)",
        fontsize=8.2,
        fontweight="semibold",
        color="#92400E",
        ha="left",
        va="center",
        linespacing=1.35,
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#FFFBEB", edgecolor="#FCD34D", lw=1.0),
    )

    fig.text(
        0.04, 0.93,
        "Energy Cost per Kilometer: EV Charging vs. Hybrid & Gasoline",
        fontsize=15, fontweight="bold", color=TEXT_DARK, ha="left", va="top",
    )
    fig.text(
        0.04, 0.87,
        "Standardized to USD/km and equivalent monthly cost for 1,200 km/month of driving",
        fontsize=10, color=TEXT_MUTED, ha="left", va="top",
    )
    add_footer(
        fig,
        f"EV: {EV_KWH_PER_KM:.2f} kWh/km (incl. loss) · Hybrid: {HYBRID_L_PER_100KM:.1f} L/100 km · "
        f"Gas: {GAS_L_PER_100KM:.1f} L/100 km · Fuel: ${PRICE_GAS:.2f}/L · {KM_PER_MONTH:,} km/mo",
    )

    out = OUT_DIR / "01-cost-per-km.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    print("Saved", out)


# ---------------------------------------------------------------------------
# Chart 2: Cumulative 12-Month Cost & Peak vs. Off-Peak Savings
# ---------------------------------------------------------------------------
def make_chart_2():
    months = np.arange(0, 13)
    series = [
        ("Gasoline (ICE)", COST_KM_GAS * KM_PER_MONTH, C_GAS, "-", 2.3, 0),
        ("EV — 100% Public DC", COST_KM_PUBLIC * KM_PER_MONTH, C_PUBLIC, "-", 2.1, 0),
        ("Hybrid (Gasoline)", COST_KM_HYBRID * KM_PER_MONTH, C_HYBRID, "--", 1.9, 0),
        ("EV — Home Peak", COST_KM_PEAK * KM_PER_MONTH, C_PEAK, "-", 2.1, 0),
        ("EV — 70% Off-Peak / 30% DC", COST_KM_MIXED * KM_PER_MONTH, C_MIXED, "--", 1.9, 0),
        ("EV — Home Off-Peak", COST_KM_OFFPEAK * KM_PER_MONTH, C_OFFPEAK, "-", 2.5, 0),
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.9), gridspec_kw={"width_ratios": [1.45, 1.0]})
    fig.subplots_adjust(left=0.07, right=0.96, top=0.77, bottom=0.17, wspace=0.33)

    # Left panel: Cumulative 12-month energy spend
    for name, mo_cost, col, ls, lw, dy in series:
        yvals = months * mo_cost
        ax1.plot(months, yvals, color=col, linestyle=ls, linewidth=lw, zorder=3)
        ax1.scatter([12], [yvals[-1]], color=col, s=34, zorder=4)
        ax1.text(
            12.28, yvals[-1] + dy,
            f"{name}\n${yvals[-1]:,.0f}/yr",
            fontsize=7.6, color=TEXT_DARK, fontweight="semibold" if "Off-Peak" in name or "Gasoline" in name else "medium",
            va="center", ha="left", linespacing=1.15,
        )

    ax1.set_xlim(0, 16.9)
    ax1.set_ylim(0, 1480)
    ax1.set_xticks([0, 3, 6, 9, 12])
    ax1.set_xticklabels(["Start", "Mo 3", "Mo 6", "Mo 9", "Mo 12"], fontsize=8.8)
    ax1.set_yticks(np.arange(0, 1401, 250))
    ax1.set_yticklabels([f"${v:,.0f}" for v in np.arange(0, 1401, 250)], fontsize=8.8)
    ax1.set_title("Cumulative 12-Month Energy Cost", fontsize=11.2, fontweight="bold", loc="left", pad=12)
    ax1.set_ylabel("Cumulative Cost (USD)", fontsize=9.3, labelpad=6)
    style_clean_ax(ax1, grid_axis="y")

    # Right panel: Annual savings vs. standard Gasoline
    annual_gas = COST_KM_GAS * KM_PER_MONTH * 12
    sav_items = [
        ("EV — Home\nOff-Peak", annual_gas - COST_KM_OFFPEAK * KM_PER_MONTH * 12, C_OFFPEAK),
        ("EV — 70/30\nMix", annual_gas - COST_KM_MIXED * KM_PER_MONTH * 12, C_MIXED),
        ("EV — Home\nPeak", annual_gas - COST_KM_PEAK * KM_PER_MONTH * 12, C_PEAK),
        ("Hybrid\n(Gasoline)", annual_gas - COST_KM_HYBRID * KM_PER_MONTH * 12, C_HYBRID),
        ("EV — 100%\nPublic DC", annual_gas - COST_KM_PUBLIC * KM_PER_MONTH * 12, C_PUBLIC),
    ]
    x = np.arange(len(sav_items))
    sav_vals = [v for _, v, _ in sav_items]
    sav_cols = [c for _, _, c in sav_items]
    ax2.bar(x, sav_vals, width=0.58, color=sav_cols, zorder=3)

    for xi, val in zip(x, sav_vals):
        ax2.text(
            xi, val + 26,
            f"${val:,.0f}",
            ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=TEXT_DARK,
        )

    # Highlight extra savings: Home Off-Peak vs. Home Peak
    sav_off = sav_vals[0]
    sav_peak = sav_vals[2]
    extra = sav_off - sav_peak
    ax2.annotate(
        f"+${extra:,.0f}/yr saved\nvs. Home Peak\n(${extra/12:.0f}/mo)",
        xy=(2, sav_peak + 85),
        xytext=(3.2, 890),
        ha="center", va="center",
        fontsize=7.9, fontweight="semibold", color="#0F766E",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#F0FDFA", edgecolor="#5EEAD4", lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C_OFFPEAK, lw=1.1, connectionstyle="arc3,rad=0.18"),
    )

    ax2.set_xticks(x)
    ax2.set_xticklabels([l for l, _, _ in sav_items], fontsize=7.9)
    ax2.set_ylim(0, 1200)
    ax2.set_yticks(np.arange(0, 1201, 250))
    ax2.set_yticklabels([f"${v:,.0f}" for v in np.arange(0, 1201, 250)], fontsize=8.8)
    ax2.set_title("Annual Savings vs. Gasoline ($1,296/yr)", fontsize=11.2, fontweight="bold", loc="left", pad=12)
    ax2.set_ylabel("Savings per Year (USD)", fontsize=9.3, labelpad=6)
    style_clean_ax(ax2, grid_axis="y")

    fig.text(
        0.04, 0.93,
        "Peak vs. Off-Peak Charging: 12-Month Cost & Annual Savings",
        fontsize=15, fontweight="bold", color=TEXT_DARK, ha="left", va="top",
    )
    fig.text(
        0.04, 0.87,
        "Shifting home charging to overnight off-peak rates amplifies savings against both peak tariffs and gasoline",
        fontsize=10, color=TEXT_MUTED, ha="left", va="top",
    )
    add_footer(
        fig,
        f"Assumptions: {KM_PER_MONTH:,} km/mo (14,400 km/yr) · Off-Peak ${RATE_OFFPEAK:.2f}/kWh · "
        f"Peak ${RATE_PEAK:.2f}/kWh · Public DC ${RATE_PUBLIC_DC:.2f}/kWh · Gas ${PRICE_GAS:.2f}/L",
    )

    out = OUT_DIR / "02-monthly-cost-peak-offpeak.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    print("Saved", out)


# ---------------------------------------------------------------------------
# Chart 3: Time Spent Plugged In vs. at a Gas Station
# ---------------------------------------------------------------------------
def make_chart_3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.7), gridspec_kw={"width_ratios": [1.05, 1.15]})
    fig.subplots_adjust(left=0.145, right=0.96, top=0.75, bottom=0.20, wspace=0.45)

    # Left panel: Single Long-Trip Stop (~300 km of added range)
    trip_labels = [
        "EV — Public DC\n(Busy Peak Queue)",
        "EV — Public DC\n(Typical Stop)",
        "Gasoline Car\n(Station Fill-Up)",
        "EV — Home AC\n(Hands-On Only)*",
    ]
    active_min = np.array([22, 22, 4, 1])      # Active charging or pumping (or plug/unplug)
    overhead_min = np.array([18, 6, 2, 0])     # Queue + payment/detour/setup overhead
    y1 = np.arange(len(trip_labels))[::-1]

    ax1.barh(y1, active_min, height=0.52, color=[C_PUBLIC, C_PUBLIC, C_GAS, C_OFFPEAK], label="Active Transfer / Plug-In", zorder=3)
    ax1.barh(y1, overhead_min, left=active_min, height=0.52, color=C_WAIT, hatch="///", edgecolor="#EA580C", linewidth=0.5, label="Queue / Detour / Payment", zorder=3)

    for yi, a, o in zip(y1, active_min, overhead_min):
        tot = a + o
        note = "  (~7 hrs parked asleep)" if tot == 1 else ""
        ax1.text(tot + 0.9, yi, f"{tot} min{note}", va="center", ha="left", fontsize=8.4, fontweight="semibold", color=TEXT_DARK)

    ax1.set_yticks(y1)
    ax1.set_yticklabels(trip_labels, fontsize=8.9, fontweight="medium")
    ax1.set_xlim(0, 50)
    ax1.set_xticks(range(0, 51, 10))
    ax1.set_xlabel("Driver Time Spent (minutes)", fontsize=9.2, labelpad=7)
    ax1.set_title("Single Stop (~300 km Added Range)", fontsize=11.2, fontweight="bold", loc="left", pad=12)
    ax1.tick_params(axis="y", length=0, pad=7)
    style_clean_ax(ax1, grid_axis="x")

    # Clean legend for left panel
    h_act = mpatches.Patch(facecolor="#94A3B8", label="Active transfer / plug-in")
    h_ovh = mpatches.Patch(facecolor=C_WAIT, hatch="///", edgecolor="#EA580C", linewidth=0.5, label="Queue / detour / payment")
    ax1.legend(handles=[h_act, h_ovh], loc="lower center", bbox_to_anchor=(0.45, -0.28), ncol=2, frameon=False, fontsize=8.0)

    # Right panel: Monthly Active Driver Time (1,200 km/month)
    mo_labels = [
        "EV — 100% Public DC\n(4 stops × ~28 min)",
        "EV — 70/30 Mix\n(Home + 1–2 DC stops)",
        "Gasoline Car\n(2 stops × ~6 min)",
        "EV — Home Overnight\n(Hands-on plug/unplug)*",
    ]
    mo_active = np.array([88, 30, 8, 4])
    mo_overhead = np.array([24, 9, 4, 0])
    y2 = np.arange(len(mo_labels))[::-1]

    ax2.barh(y2, mo_active, height=0.52, color=[C_PUBLIC, C_MIXED, C_GAS, C_OFFPEAK], zorder=3)
    ax2.barh(y2, mo_overhead, left=mo_active, height=0.52, color=C_WAIT, hatch="///", edgecolor="#EA580C", linewidth=0.5, zorder=3)

    for yi, a, o in zip(y2, mo_active, mo_overhead):
        tot = a + o
        extra = "  (~28 hrs overnight)" if tot == 4 else ""
        ax2.text(tot + 2.2, yi, f"{tot} min/mo{extra}", va="center", ha="left", fontsize=8.4, fontweight="semibold", color=TEXT_DARK)

    ax2.set_yticks(y2)
    ax2.set_yticklabels(mo_labels, fontsize=8.9, fontweight="medium")
    ax2.set_xlim(0, 146)
    ax2.set_xticks(range(0, 141, 20))
    ax2.set_xlabel("Active Waiting & Handling Time (minutes / month)", fontsize=9.2, labelpad=7)
    ax2.set_title("Monthly Driver Time (1,200 km / month)", fontsize=11.2, fontweight="bold", loc="left", pad=12)
    ax2.tick_params(axis="y", length=0, pad=7)
    style_clean_ax(ax2, grid_axis="x")

    # Small explanatory note inside right panel bottom
    ax2.text(
        0.99, 0.06,
        "*Home AC charging takes hours\nwhile parked, but only ~1 min\nof hands-on driver effort.",
        transform=ax2.transAxes,
        fontsize=7.6, color="#0F766E", ha="right", va="bottom",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#F0FDFA", edgecolor="#99F6E4", lw=0.8),
    )

    fig.text(
        0.04, 0.93,
        "Time Spent Plugged In vs. at a Gas Station",
        fontsize=15, fontweight="bold", color=TEXT_DARK, ha="left", va="top",
    )
    fig.text(
        0.04, 0.87,
        "Why long trips & public-only charging add wait time — while overnight home charging saves active driver minutes",
        fontsize=10, color=TEXT_MUTED, ha="left", va="top",
    )
    add_footer(
        fig,
        "Assumptions: 300 km range top-up ≈ 51 kWh EV or 22.5 L gas · DC fast charge avg ≈ 140 kW (10–80% curve) · "
        "Home AC = 7.4 kW (~7 hrs idle overnight)",
    )

    out = OUT_DIR / "03-time-refueling-vs-charging.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    print("Saved", out)


# ---------------------------------------------------------------------------
# Chart 4: Practical Convenience & Route Decision Matrix (2x2 Quadrant)
# ---------------------------------------------------------------------------
def make_chart_4():
    fig, ax = plt.subplots(figsize=(11.8, 7.2))
    fig.subplots_adjust(left=0.175, right=0.96, top=0.81, bottom=0.195)

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_xticks([2.5, 7.5])
    ax.set_xticklabels(["Scarce Public Chargers\n(Rural / Long Highway Gaps)", "Abundant Public Chargers\n(Urban / Fast-Charge Corridors)"], fontsize=9.6, fontweight="semibold", color=TEXT_DARK)
    ax.set_yticks([2.5, 7.5])
    ax.set_yticklabels(["No Home\nCharging\n(Apartment /\nStreet Park)", "Reliable Home\nCharging\n(Garage /\nDriveway)"], fontsize=9.3, fontweight="semibold", color=TEXT_DARK)
    ax.tick_params(length=0, pad=10)

    # Quadrant specs: (x, y, bg, border, badge_bg, badge_fg, badge_text, title, body, cost_tag)
    quads = [
        (
            0.15, 5.15, "#EFF6FF", "#93C5FD", "#1D4ED8", "#FFFFFF",
            "COMMUTE EV  ·  HYBRID FOR LONG TRIPS",
            "EV Daily  /  PHEV or Hybrid",
            "• Home overnight charging handles\n  daily trips at the lowest cost.\n• Frequent long routes with sparse\n  chargers add queue & detour time.\n• Consider a PHEV/hybrid if long\n  unplanned trips dominate.",
            "Daily Cost: ~$0.020/km (Home Off-Peak)",
        ),
        (
            5.15, 5.15, "#F0FDFA", "#5EEAD4", "#0F766E", "#FFFFFF",
            "BEST OVERALL FIT",
            "Battery Electric Vehicle (EV)",
            "• Lowest monthly energy cost when\n  charging overnight off-peak.\n• Only ~4 min/month hands-on time;\n  public fast chargers cover road trips.\n• Strongest fit for both everyday\n  drivers and predictable local fleets.",
            "Est. Cost: ~$0.020–$0.037/km (70/30 Mix)",
        ),
        (
            0.15, 0.15, "#FEF2F2", "#FCA5A5", "#B91C1C", "#FFFFFF",
            "CONVENIENCE PRIORITY",
            "Hybrid or Gasoline Car",
            "• Avoids scarce-charger detours\n  and waiting on daily/long routes.\n• Fast ~6 min fill-ups with wide\n  station availability.\n• Hybrid cuts fuel cost by ~36%\n  compared with standard gasoline.",
            "Est. Cost: ~$0.058/km (Hybrid) · $0.090 (Gas)",
        ),
        (
            5.15, 0.15, "#FFFBEB", "#FCD34D", "#B45309", "#FFFFFF",
            "DEPENDS ON PUBLIC DC RATES",
            "EV (Off-Peak DC)  or  Hybrid",
            "• Public charging is accessible,\n  but driver wait time rises (~112 min/mo).\n• At $0.45/kWh DC rates, an EV costs\n  more per km than a hybrid.\n• Check local DC tariffs & off-peak\n  membership plans before choosing.",
            "Est. Cost: ~$0.077/km (Public DC) vs $0.058",
        ),
    ]

    for qx, qy, qbg, qbd, bbg, bfg, badge, title, body, ctag in quads:
        card = FancyBboxPatch(
            (qx, qy), 4.70, 4.70,
            boxstyle="round,pad=0.05,rounding_size=0.22",
            facecolor=qbg, edgecolor=qbd, linewidth=1.6, zorder=1,
        )
        ax.add_patch(card)

        # Pill badge
        ax.text(
            qx + 0.30, qy + 4.18,
            badge,
            fontsize=7.3, fontweight="bold", color=bfg,
            ha="left", va="center", zorder=3,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=bbg, edgecolor="none"),
        )
        # Main recommendation title
        ax.text(
            qx + 0.30, qy + 3.45,
            title,
            fontsize=12.4, fontweight="bold", color=TEXT_DARK,
            ha="left", va="center", zorder=3,
        )
        # Bullet points
        ax.text(
            qx + 0.30, qy + 2.95,
            body,
            fontsize=8.8, color=TEXT_MUTED,
            ha="left", va="top", linespacing=1.42, zorder=3,
        )
        # Bottom cost pill inside card
        ax.text(
            qx + 0.30, qy + 0.42,
            ctag,
            fontsize=8.1, fontweight="semibold", color=TEXT_DARK,
            ha="left", va="center", zorder=3,
            bbox=dict(boxstyle="round,pad=0.30", facecolor="#FFFFFF", edgecolor=qbd, lw=0.9),
        )

    for sp in ax.spines.values():
        sp.set_visible(False)

    ax.set_xlabel("Public Charger Availability on Daily & Long Routes  →", fontsize=9.8, fontweight="bold", labelpad=14, color=TEXT_MUTED)
    ax.set_ylabel("Overnight / Home Charging Access  →", fontsize=9.8, fontweight="bold", labelpad=14, color=TEXT_MUTED)

    fig.text(
        0.04, 0.94,
        "Practical Decision Guide: EV vs. Hybrid vs. Gasoline",
        fontsize=15, fontweight="bold", color=TEXT_DARK, ha="left", va="top",
    )
    fig.text(
        0.04, 0.885,
        "Matching vehicle choice to home charging access and public charger coverage for drivers & fleet managers",
        fontsize=10, color=TEXT_MUTED, ha="left", va="top",
    )
    add_footer(
        fig,
        "Synthesized from illustrative cost & time scenarios (1,200 km/mo). "
        "Update cost tags once local utility & fuel records are collected.",
    )

    out = OUT_DIR / "04-convenience-decision-matrix.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_chart_1()
    make_chart_2()
    make_chart_3()
    make_chart_4()
    print("All 4 charts generated successfully.")
