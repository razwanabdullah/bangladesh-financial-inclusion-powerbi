import csv, sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA, YELLOW, GREY = "#257de0", "#f47230", "#00b894", "#f2a600", "#b4b4b4"
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
NOTE = "Preview made with Python from the project data. Not a Power BI screenshot."
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": GRID,
                     "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2})

def frame(title, sub, left=0.08):
    fig, ax = plt.subplots(figsize=(12, 6.75), dpi=110)
    fig.subplots_adjust(left=left, right=0.78, top=0.80, bottom=0.17)
    fig.text(0.08, 0.92, title, fontsize=18, weight="bold", color=TXT)
    fig.text(0.08, 0.865, sub, fontsize=12, color=TXT2)
    fig.text(0.08, 0.025, NOTE, fontsize=9.5, color=TXT2, style="italic")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    return fig, ax

def findex(src, out):
    d = {(r["country_code"], int(r["year"]), r["indicator_id"]): float(r["value"]) for r in csv.DictReader(open(src))}
    # 1 line chart
    fig, ax = frame("Account ownership fell in Bangladesh as the region rose",
                    "Adults (15+) with an account, %, Global Findex surveys 2011 to 2024")
    series = [("BGD", "Bangladesh", BLUE), ("SAS", "South Asia", ORANGE), ("LMC", "Lower middle income", AQUA), ("WLD", "World", YELLOW)]
    for code, name, col in series:
        ys = [y for y in (2011, 2014, 2017, 2021, 2024) if (code, y, "account.t.d") in d]
        vs = [d[(code, y, "account.t.d")] for y in ys]
        ax.plot(ys, vs, color=col, lw=2.5 if code == "BGD" else 2, marker="o", ms=8, mec="white", mew=2, zorder=3 if code == "BGD" else 2)
        dy = {"WLD": 7, "SAS": -7}.get(code, 0)
        ax.annotate(f"{name} {vs[-1]:.1f}%", (ys[-1], vs[-1]), xytext=(10, dy), textcoords="offset points",
                    va="center", color=TXT, fontsize=11, weight="bold" if code == "BGD" else "normal")
    ax.annotate("52.8% in 2021", (2021, d[("BGD", 2021, "account.t.d")]), xytext=(0, 12), textcoords="offset points", ha="center", color=TXT, fontsize=10)
    ax.set_xticks([2011, 2014, 2017, 2021, 2024]); ax.set_ylim(0, 100); ax.set_ylabel("% of adults")
    fig.savefig(f"{out}/preview-account-trend.png"); plt.close(fig)
    # 2 bars: phone vs account 2024 by country
    fig, ax = frame("Most adults own a phone. Far fewer have an account",
                    "Share of adults (15+), 2024 survey")
    codes = [("BGD", "Bangladesh"), ("IND", "India"), ("PAK", "Pakistan"), ("NPL", "Nepal"), ("LKA", "Sri Lanka"), ("SAS", "South Asia")]
    x = range(len(codes)); w = 0.38
    ph = [d[(c, 2024, "con1")] for c, _ in codes]; ac = [d[(c, 2024, "account.t.d")] for c, _ in codes]
    b1 = ax.bar([i - w/2 - 0.01 for i in x], ph, w, color=GREY, label="Owns a mobile phone")
    b2 = ax.bar([i + w/2 + 0.01 for i in x], ac, w, color=BLUE, label="Has an account")
    for bars in (b1, b2):
        for b in bars: ax.text(b.get_x() + b.get_width()/2, b.get_height() + 1.2, f"{b.get_height():.0f}%", ha="center", color=TXT, fontsize=10)
    ax.set_xticks(list(x)); ax.set_xticklabels([n for _, n in codes]); ax.set_ylim(0, 100); ax.set_ylabel("% of adults")
    ax.legend(frameon=False, loc="upper right", ncol=2, bbox_to_anchor=(1.0, 1.08))
    fig.savefig(f"{out}/preview-phone-vs-account.png"); plt.close(fig)
    # 3 gender gap
    fig, ax = frame("Women in Bangladesh trail men by 20 points",
                    "Adults (15+) with an account in Bangladesh, by gender, %")
    ys = [2011, 2014, 2017, 2021, 2024]
    for iid, name, col in (("account.t.d.2", "Men", ORANGE), ("account.t.d.1", "Women", BLUE)):
        vs = [d[("BGD", y, iid)] for y in ys]
        ax.plot(ys, vs, color=col, lw=2, marker="o", ms=8, mec="white", mew=2)
        ax.annotate(f"{name} {vs[-1]:.1f}%", (ys[-1], vs[-1]), xytext=(10, 0), textcoords="offset points", va="center", color=TXT)
    ax.set_xticks(ys); ax.set_ylim(0, 80); ax.set_ylabel("% of adults")
    fig.savefig(f"{out}/preview-gender-gap.png"); plt.close(fig)

def peers(fin_src, ag_src, out):
    f = {(r["BankKey"], int(r["Year"]), r["MetricID"]): float(r["Value"]) for r in csv.DictReader(open(fin_src))}
    a = {(r["BankKey"], r["PeriodEnd"], r["MetricID"]): float(r["Value"]) for r in csv.DictReader(open(ag_src))}
    banks = [("Prime Bank PLC", "Prime Bank"), ("Trust Bank PLC", "Trust Bank"), ("Bank Asia PLC", "Bank Asia"),
             ("Eastern Bank PLC", "Eastern Bank"), ("Mutual Trust Bank PLC", "Mutual Trust Bank")]
    # 1 total assets 2025
    fig, ax = frame("Five banks of similar size", "Total assets at end of 2025, Tk billion (from each bank's annual report)", left=0.19)
    vals = [(n, f[(k, 2025, "total_assets_tk_mn")] / 1000) for k, n in banks]
    vals.sort(key=lambda t: t[1])
    cols = [BLUE if n == "Prime Bank" else GREY for n, _ in vals]
    ax.barh([n for n, _ in vals], [v for _, v in vals], color=cols, height=0.6)
    for i, (n, v) in enumerate(vals): ax.text(v + 8, i, f"{v:,.0f}", va="center", color=TXT)
    ax.grid(axis="y", visible=False); ax.grid(axis="x", color=GRID); ax.set_xlabel("Tk billion")
    fig.text(0.08, 0.065, "Mutual Trust Bank: consolidated figure. Others: bank-only.", fontsize=9.5, color=TXT2)
    fig.savefig(f"{out}/preview-total-assets.png"); plt.close(fig)
    # 2 NPL trend
    fig, ax = frame("Bad-loan ratios fell in 2025", "Non-performing loan ratio, % of loans, as reported")
    pal = {"Prime Bank": BLUE, "Trust Bank": ORANGE, "Bank Asia": AQUA, "Eastern Bank": YELLOW, "Mutual Trust Bank": "#ee7fac"}
    for k, n in banks:
        ys = [y for y in range(2020, 2026) if (k, y, "npl_ratio_pct") in f]
        if not ys: continue
        vs = [f[(k, y, "npl_ratio_pct")] for y in ys]
        ax.plot(ys, vs, color=pal[n], lw=2.5 if n == "Prime Bank" else 2, marker="o", ms=8, mec="white", mew=2)
        dy = {"Prime Bank": 5, "Eastern Bank": -5}.get(n, 0)
        ax.annotate(f"{n} {vs[-1]:.1f}% ({ys[-1]})", (ys[-1], vs[-1]), xytext=(10, dy), textcoords="offset points", va="center", color=TXT, fontsize=10)
    ax.set_xticks(range(2020, 2026)); ax.set_ylim(0, 13); ax.set_ylabel("% of loans")
    fig.savefig(f"{out}/preview-npl.png"); plt.close(fig)
    # 3 agent outlets over quarters (excluding Bank Asia, shown in note)
    fig, ax = frame("Agent banking outlets by quarter", "Outlets at quarter end (Bangladesh Bank). Bank Asia, at about 5,200, is left off the scale.")
    qs = ["2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    lab = ["Jun 25", "Sep 25", "Dec 25", "Mar 26", "Jun 26", "Sep 26"]
    for k, n in banks:
        if k in ("Bank Asia PLC", "Trust Bank PLC"): continue
        vs = [a[(k, q, "outlets")] for q in qs]
        ax.plot(range(len(qs)), vs, color=pal[n], lw=2.5 if n == "Prime Bank" else 2, marker="o", ms=8, mec="white", mew=2)
        ax.annotate(f"{n} {vs[-1]:.0f}", (len(qs) - 1, vs[-1]), xytext=(10, 0), textcoords="offset points", va="center", color=TXT)
    ax.set_xticks(range(len(qs))); ax.set_xticklabels(lab); ax.set_ylim(0, 260); ax.set_ylabel("Outlets")
    fig.text(0.08, 0.065, "Trust Bank has no agent banking in Bangladesh Bank's reports.", fontsize=9.5, color=TXT2)
    fig.savefig(f"{out}/preview-agent-outlets.png"); plt.close(fig)

if __name__ == "__main__":
    findex(sys.argv[1], sys.argv[2]); peers(sys.argv[3], sys.argv[4], sys.argv[5])
