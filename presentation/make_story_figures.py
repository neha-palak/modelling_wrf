"""Extra analysis figures for the monsoon-onset presentation (22-27 June 2023, WRF-Chem 02_CTRL_NOISE).

Run from the repo root:  python3 presentation/make_story_figures.py
Reads the city time-series CSV the classroom kit already produced; writes PNGs to presentation/figures/.
"""
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "wrf_classroom_kit/WRF_Classroom_Work/RESULTS/WRF_02_CTRL_NOISE_full_complete_Plots/tables/city_timeseries_full.csv"
OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)

# Palette (validated reference instance): categorical slots in fixed order, gray for context.
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = (
    "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948")
GRAY, INK, INK2, SURFACE = "#b9b8b2", "#0b0b0b", "#52514e", "#fcfcfb"
DIVERGING = LinearSegmentedColormap.from_list("bwr", ["#184f95", "#6da7ec", "#f0efec", "#ec8a89", "#a92e2d"])

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": INK2, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "text.color": INK, "font.size": 12, "axes.titlesize": 14, "axes.titleweight": "bold",
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": "#e6e5e0", "grid.linewidth": 0.8, "lines.linewidth": 2,
})

IST = pd.Timedelta(hours=5, minutes=30)


def load():
    df = pd.read_csv(CSV)
    p = df.pivot_table(index=["city", "time_utc"], columns="field", values="display_value").reset_index()
    p["t_utc"] = pd.to_datetime(p.time_utc).dt.tz_localize(None)
    p["t"] = p.t_utc + IST  # plot in local time (IST) - easier to narrate
    p["RAIN_TOTAL"] = p.RAINC + p.RAINNC
    return p


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("wrote", OUT / name)


def fmt_time(ax):
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d Jun"))
    ax.xaxis.set_minor_locator(mdates.HourLocator(byhour=[12]))


def delhi_story(p):
    """Stacked small multiples: the monsoon arrives in Delhi. One y-scale per panel."""
    d = p[(p.city == "Delhi") & (p.t_utc > p.t_utc.min())]
    rain_start, rain_end = pd.Timestamp("2023-06-26 00:00"), pd.Timestamp("2023-06-26 15:30")
    fig, axes = plt.subplots(6, 1, figsize=(12, 13), sharex=True)
    panels = [
        ("2 m temperature (°C)", [("T2", RED, None)]),
        ("2 m humidity Q2 (g/kg)", [("Q2", AQUA, None)]),
        ("U10 wind (m/s)\n+ westerly / − easterly", [("U10", VIOLET, None)]),
        ("Rain rate (mm/h)", [("RAIN_RATE", BLUE, None)]),
        ("Boundary-layer height (m)", [("PBLH", GREEN, None)]),
        ("Aerosol (µg/m³)", [("TOT_DUST", YELLOW, "Dust"), ("PM2_5_DRY", ORANGE, "PM2.5")]),
    ]
    for ax, (label, series) in zip(axes, panels):
        for field, color, name in series:
            if field == "RAIN_RATE":
                ax.bar(d.t, d[field], width=0.11, color=color, align="center")
            else:
                ax.plot(d.t, d[field], color=color, label=name)
        ax.set_ylabel(label, fontsize=10.5)
        ax.axvspan(rain_start, rain_end, color=BLUE, alpha=0.08, lw=0)
        if len(series) > 1:
            for field, color, name in series:  # direct labels at last point
                ax.annotate(name, (d.t.iloc[-1], d[field].iloc[-1]), xytext=(6, 0),
                            textcoords="offset points", color=INK2, fontsize=10, va="center")
            ax.legend(loc="upper right", frameon=False, fontsize=10, ncol=2)
    axes[2].axhline(0, color=INK2, lw=0.8)
    axes[0].set_title("Delhi, 22–27 June 2023: a dusty heatwave turns into monsoon rain", loc="left")
    axes[0].text(rain_start, axes[0].get_ylim()[1], " heavy rain", color=BLUE, va="top", fontsize=10)
    fmt_time(axes[-1])
    axes[-1].set_xlabel("Local time (IST)")
    save(fig, "01_delhi_monsoon_arrival.png")


def pressure_anomaly(p):
    """Surface pressure minus each city's own mean - removes the elevation offset."""
    q = p[p.t_utc > p.t_utc.min()].copy()
    q["dP"] = q.PSFC - q.groupby("city").PSFC.transform("mean")
    fig, ax = plt.subplots(figsize=(12, 5.5))
    highlight = {"Kolkata": BLUE, "Delhi": ORANGE, "Mumbai": AQUA}
    for city, g in q.groupby("city"):
        if city in highlight:
            continue
        ax.plot(g.t, g.dP, color=GRAY, lw=1.2, alpha=0.8)
    for city, c in highlight.items():
        g = q[q.city == city]
        ax.plot(g.t, g.dP, color=c, lw=2.4, label=city)
        ax.annotate(city, (g.t.iloc[-1], g.dP.iloc[-1]), xytext=(6, 0), textcoords="offset points",
                    color=INK2, va="center")
    ax.axhline(0, color=INK2, lw=0.8)
    ax.set_ylabel("Pressure minus city mean (hPa)")
    ax.set_title("A low-pressure dip passes over Kolkata on 24–25 June (other cities in gray)", loc="left")
    ax.legend(frameon=False, loc="lower left")
    fmt_time(ax)
    ax.set_xlabel("Local time (IST)")
    save(fig, "02_pressure_anomaly.png")

    # Also the raw 980-1020 hPa view requested in objective.txt, with off-scale cities noted.
    fig, ax = plt.subplots(figsize=(12, 5.5))
    low = []
    for city, g in q.groupby("city"):
        if g.PSFC.max() < 980:
            low.append(f"{city} ({g.PSFC.mean():.0f})")
            continue
        c = highlight.get(city, GRAY)
        ax.plot(g.t, g.PSFC, color=c, lw=2.4 if city in highlight else 1.2)
        ax.annotate(city, (g.t.iloc[-1], g.PSFC.iloc[-1]), xytext=(6, 0), textcoords="offset points",
                    color=INK2, va="center", fontsize=10)
    ax.set_ylim(980, 1020)
    ax.set_ylabel("Surface pressure (hPa)")
    ax.set_title("Surface pressure, 980–1020 hPa (sea-level cities)", loc="left")
    ax.text(0.01, 0.03, "Off this scale because of elevation (mean hPa): " + ", ".join(low),
            transform=ax.transAxes, color=INK2, fontsize=10)
    fmt_time(ax)
    ax.set_xlabel("Local time (IST)")
    save(fig, "02b_pressure_980_1020.png")


def rain_totals(p):
    last = p[p.t_utc == p.t_utc.max()].set_index("city")
    last = last.assign(total=last.RAINC + last.RAINNC).sort_values("total")
    fig, ax = plt.subplots(figsize=(11, 5.5))
    y = np.arange(len(last))
    ax.barh(y, last.RAINC, color=BLUE, height=0.6, label="Convective scheme (RAINC)")
    ax.barh(y, last.RAINNC, left=last.RAINC, color=ORANGE, height=0.6, label="Grid-scale / resolved (RAINNC)",
            edgecolor=SURFACE, linewidth=2)
    for yi, tot in zip(y, last.total):
        ax.text(tot + 2, yi, f"{tot:.0f} mm", va="center", color=INK, fontsize=10.5)
    ax.set_yticks(y, last.index)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Accumulated rain, 22–27 June (mm)")
    ax.set_title("Who got the monsoon? Mumbai 112 mm, Pune next door only 3 mm", loc="left")
    ax.legend(frameon=False, loc="lower right")
    save(fig, "03_rain_totals.png")


def diurnal(p):
    """Delhi diurnal composite: PBLH and PM2.5 on two panels (no dual axis)."""
    d = p[(p.city == "Delhi") & (p.t_utc > p.t_utc.min()) & (p.t < "2023-06-25 23:00")]  # pre-rain days
    d = d.assign(h=d.t.dt.hour + d.t.dt.minute / 60)
    g = d.groupby("h")[["PBLH", "PM2_5_DRY", "BC1"]].mean()
    fig, axes = plt.subplots(2, 1, figsize=(10, 7.5), sharex=True)
    axes[0].plot(g.index, g.PBLH, color=GREEN, marker="o", ms=8)
    axes[0].set_ylabel("Boundary-layer height (m)")
    axes[0].set_title("Delhi daily cycle (pre-rain days):\nthe lid comes down at night, PM2.5 goes up", loc="left")
    axes[1].plot(g.index, g.PM2_5_DRY, color=ORANGE, marker="o", ms=8)
    axes[1].set_ylabel("PM2.5 (µg/m³)")
    for ax, col in ((axes[0], "PBLH"), (axes[1], "PM2_5_DRY")):
        for h in (g[col].idxmax(), g[col].idxmin()):
            ax.annotate(f"{g.loc[h, col]:.0f}", (h, g.loc[h, col]), xytext=(0, 10), textcoords="offset points",
                        ha="center", color=INK, fontsize=10.5)
    for ax in axes:
        lo, hi = ax.get_ylim(); ax.set_ylim(lo, hi + 0.12 * (hi - lo))
    axes[1].set_xticks(g.index, [f"{int(h):02d}:{int(round(h % 1 * 60)):02d}" for h in g.index])
    axes[1].set_xlabel("Local time (IST), 3-hourly model output")
    save(fig, "04_delhi_diurnal_pblh_pm25.png")


def before_after(p):
    d = p[(p.city == "Delhi") & (p.t_utc > p.t_utc.min())]
    pre = d[d.t < "2023-06-26 02:00"]
    post = d[d.t >= "2023-06-26 05:00"]
    fields = {"TOT_DUST": "Dust", "PM10": "PM10", "PM2_5_DRY": "PM2.5", "PBLH": "Boundary layer height",
              "T2": "Temperature", "BC1": "Black carbon"}
    chg = pd.Series({lab: 100 * (post[f].mean() / pre[f].mean() - 1) for f, lab in fields.items()}).sort_values()
    fig, ax = plt.subplots(figsize=(10, 5))
    colors = [BLUE if v < 0 else RED for v in chg]
    ax.barh(chg.index, chg.values, color=colors, height=0.6)
    for i, v in enumerate(chg):
        ax.text(v + (2 if v >= 0 else -2), i, f"{v:+.0f}%", va="center", ha="left" if v >= 0 else "right",
                color=INK, fontsize=11)
    ax.axvline(0, color=INK2, lw=0.9)
    ax.grid(axis="y", visible=False)
    ax.set_xlim(chg.min() - 20, chg.max() + 25)
    ax.set_xlabel("Change in mean, after rain vs before (%)")
    ax.set_title("Delhi after the rain: dust washed out, black carbon goes up", loc="left")
    save(fig, "05_delhi_before_after_rain.png")


def correlation(p):
    v = {"T2": "Temp", "Q2": "Humidity", "PSFC": "Pressure", "WIND_SPEED": "Wind", "PBLH": "PBL height",
         "HFX": "Sens. heat", "SWDOWN": "Sunlight", "RAIN_RATE": "Rain rate", "PM2_5_DRY": "PM2.5",
         "PM10": "PM10", "TOT_DUST": "Dust", "BC1": "Black C", "so2": "SO2"}
    for city, fname in (("Delhi", "06_corr_delhi.png"), (None, "06b_corr_all_cities.png")):
        q = p[p.t_utc > p.t_utc.min()]
        if city:
            q = q[q.city == city]
        c = q[list(v)].rename(columns=v).corr("spearman")
        mask = np.triu(np.ones_like(c, bool), 1)
        fig, ax = plt.subplots(figsize=(10, 8.5))
        im = ax.imshow(np.ma.array(c, mask=mask), cmap=DIVERGING, vmin=-1, vmax=1)
        ax.set_xticks(range(len(c)), c.columns, rotation=45, ha="right")
        ax.set_yticks(range(len(c)), c.index)
        ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(False)
        for i in range(len(c)):
            for j in range(i + 1):
                r = c.iat[i, j]
                ax.text(j, i, f"{r:.2f}", ha="center", va="center", fontsize=8.5,
                        color=SURFACE if abs(r) > 0.6 else INK)
        fig.colorbar(im, ax=ax, shrink=0.7, label="Spearman rank correlation")
        title = f"{city}: how the variables move together" if city else "All 10 cities pooled"
        ax.set_title(title + " (3-hourly, n=" + str(len(q)) + ")", loc="left")
        save(fig, fname)


def pm_composition(p):
    q = p[p.t_utc > p.t_utc.min()]
    g = q.groupby("city")[["PM2_5_DRY", "PM10", "TOT_DUST"]].mean().sort_values("PM2_5_DRY")
    fig, ax = plt.subplots(figsize=(11, 5.5))
    y = np.arange(len(g))
    ax.barh(y + 0.2, g.PM10, height=0.38, color=YELLOW, label="PM10")
    ax.barh(y - 0.2, g.PM2_5_DRY, height=0.38, color=ORANGE, label="PM2.5")
    for yi, (pm25, pm10) in enumerate(zip(g.PM2_5_DRY, g.PM10)):
        ax.text(pm10 + 4, yi + 0.2, f"PM2.5/PM10 = {pm25 / pm10:.2f}", va="center", fontsize=9.5, color=INK2)
    ax.set_yticks(y, g.index)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Mean concentration 22–27 June (µg/m³)")
    ax.set_title("Delhi is dusty (low PM2.5/PM10); Surat is smoky (high ratio)", loc="left")
    ax.legend(frameon=False, loc="lower right")
    save(fig, "07_pm_by_city.png")


if __name__ == "__main__":
    data = load()
    delhi_story(data)
    pressure_anomaly(data)
    rain_totals(data)
    diurnal(data)
    before_after(data)
    correlation(data)
    pm_composition(data)
