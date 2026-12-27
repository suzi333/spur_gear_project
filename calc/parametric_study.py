import os
import csv
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")                      # saves figures without opening a window
import matplotlib.pyplot as plt

from gear_calc import gear_geometry, gear_loads
from stress_calc import (kv_factor, agma_bending, cp_factor, geometry_factor_I,
                         agma_contact, allowable_strengths, factors_of_safety)

# ---------------- Fixed inputs (same as the baseline design) ----------------
Np, Ng = 21, 73                 # teeth stay fixed, only module and face width change
phi = 20                        # pressure angle, deg
P = 7500                        # power, W
n1 = 1440                       # pinion speed, rpm
Qv = 7                          # AGMA quality number
Ks, KB, Cf = 1.0, 1.0, 1.0      # size, rim thickness, surface condition
KT, KR, CH = 1.0, 1.0, 1.0      # temperature, reliability (0.99), hardness ratio
grade, HB = 1, 300              # AGMA grade 1, 300 HB
E, nu = 207e9, 0.3              # steel, Pa

# looked up from the textbook (same values as the baseline run)
J = 0.335                       # AGMA bending geometry factor, 21 mating with 73
YN, ZN = 0.94, 0.90             # life factors at 8.64e8 cycles

rho = 7850                      # steel density, kg/m3
bore1, bore2 = 0.030, 0.060     # bores of pinion and gear, m (used only for mass)

# ---------------- Design rules ----------------
FOS_TARGET = 1.5                # target for both bending and contact
F_MIN_RATIO, F_MAX_RATIO = 8, 14   # face width limits, in multiples of module

def km_factor(F_mm):
    # load distribution factor from face width (table rule, state this in the report):
    # 1.3 up to 50 mm, then rising linearly to 1.4 at 150 mm
    if F_mm <= 50:
        return 1.3
    return 1.3 + 0.1 * (min(F_mm, 150) - 50) / 100

def evaluate(m_mm, F_mm, Ko=1.0):
    # m_mm and F_mm in millimetres; everything inside is SI
    m, F = m_mm / 1000, F_mm / 1000
    geo = gear_geometry(m, Np, Ng, phi)
    loads = gear_loads(P, n1, geo["d1"], phi)
    Wt, V = loads["W_t"], loads["V"]

    Kv = kv_factor(V, Qv)
    B = 0.25 * (12 - Qv) ** (2 / 3)
    A = 50 + 56 * (1 - B)
    V_max = (A + (Qv - 3)) ** 2 / 200          # validity limit of the Kv equation, m/s
    Km = km_factor(F_mm)

    s_b = agma_bending(Wt, F, m, Ko, Kv, Ks, Km, KB, J)
    Cp = cp_factor(E, nu)
    I = geometry_factor_I(phi, Np, Ng)
    s_c = agma_contact(Wt, F, geo["d1"], Cp, Ko, Kv, Ks, Km, Cf, I)

    S = allowable_strengths(HB, grade)
    fos = factors_of_safety(S["St"], S["Sc"], YN, ZN, CH, KT, KR, s_b, s_c)

    # approximate mass: solid discs at root diameter minus the bores
    area1 = math.pi / 4 * (geo["d1_r"] ** 2 - bore1 ** 2)
    area2 = math.pi / 4 * (geo["d2_r"] ** 2 - bore2 ** 2)
    mass = rho * F * (area1 + area2)

    return {"m": m_mm, "F": F_mm, "Ko": Ko, "V": V, "V_ok": V <= V_max, "Kv": Kv, "Km": Km,
            "sigma_b": s_b / 1e6, "sigma_c": s_c / 1e6,
            "SF": fos["SF"], "SH": fos["SH"], "mass": mass}

def sweep(Ko, modules, F_values):
    rows = []
    for m in modules:
        for F in F_values:
            if not (F_MIN_RATIO * m <= F <= F_MAX_RATIO * m):
                continue                        # outside the allowed F/m range
            rows.append(evaluate(m, F, Ko))
    return rows

def feasible(rows):
    return [r for r in rows if r["SF"] >= FOS_TARGET and r["SH"] >= FOS_TARGET and r["V_ok"]]

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    fig_dir = os.path.join(here, "..", "figures")
    rep_dir = os.path.join(here, "..", "report")
    os.makedirs(fig_dir, exist_ok=True)
    os.makedirs(rep_dir, exist_ok=True)

    # ---- 1. baseline check (must reproduce the Day 2 results) ----
    base = evaluate(4, 40, 1.0)
    print(f"Baseline m=4, F=40, Ko=1.0: SF = {base['SF']:.2f} (expect 5.90), "
          f"SH = {base['SH']:.2f} (expect 1.82)")

    modules = [3, 3.5, 4, 5, 6]                 # mm
    F_values = list(range(20, 81))              # mm, 1 mm steps
    all_rows = {}

    # ---- 2. sweep for three overload factors ----
    for Ko in (1.0, 1.25, 1.5):
        rows = sweep(Ko, modules, F_values)
        all_rows[Ko] = rows
        ok = sorted(feasible(rows), key=lambda r: r["mass"])
        print(f"\nKo = {Ko}: {len(ok)} feasible designs. Five lightest:")
        print("   m     F    SF     SH    mass(kg)")
        for r in ok[:5]:
            print(f"  {r['m']:<4} {r['F']:<4} {r['SF']:<6.2f} {r['SH']:<6.2f} {r['mass']:.2f}")
        std = [r for r in ok if r["m"] in (3, 4, 5, 6)]      # first-choice modules only
        if std:
            r = std[0]
            print(f"  Lightest with first-choice module: m={r['m']}, F={r['F']}, "
                  f"SF={r['SF']:.2f}, SH={r['SH']:.2f}, mass={r['mass']:.2f} kg")

    # ---- 3. save every result to csv ----
    with open(os.path.join(rep_dir, "parametric_results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(all_rows[1.0][0].keys()))
        w.writeheader()
        for Ko in all_rows:
            w.writerows(all_rows[Ko])

    # ---- 4. plots (Ko = 1.0) ----
    rows = all_rows[1.0]
    fig1, ax1 = plt.subplots(figsize=(7, 4.5))
    fig2, ax2 = plt.subplots(figsize=(7, 4.5))
    for m in modules:
        sub = [r for r in rows if r["m"] == m]
        ax1.plot([r["F"] for r in sub], [r["SF"] for r in sub], label=f"m = {m} mm")
        ax2.plot([r["F"] for r in sub], [r["SH"] for r in sub], label=f"m = {m} mm")
    for ax, name in ((ax1, "Bending factor of safety SF"), (ax2, "Contact factor of safety SH")):
        ax.axhline(FOS_TARGET, color="k", linestyle="--", linewidth=1, label="target 1.5")
        ax.set_xlabel("Face width F (mm)")
        ax.set_ylabel(name)
        ax.grid(alpha=0.3)
        ax.legend()
    fig1.tight_layout(); fig1.savefig(os.path.join(fig_dir, "day5_SF_vs_F.png"), dpi=200)
    fig2.tight_layout(); fig2.savefig(os.path.join(fig_dir, "day5_SH_vs_F.png"), dpi=200)

    # design map: minimum of SF and SH over a fine grid of m and F
    m_grid = np.arange(3.0, 6.01, 0.05)
    F_grid = np.arange(20, 81, 1.0)
    Z = np.array([[min(evaluate(m, F, 1.0)["SF"], evaluate(m, F, 1.0)["SH"]) for F in F_grid]
                  for m in m_grid])
    fig3, ax3 = plt.subplots(figsize=(7, 5))
    cs = ax3.contourf(F_grid, m_grid, Z, levels=20, cmap="viridis")
    fig3.colorbar(cs, label="min(SF, SH)")
    ax3.contour(F_grid, m_grid, Z, levels=[FOS_TARGET], colors="red", linewidths=2)
    ax3.plot(F_grid, F_grid / F_MIN_RATIO, "w--", linewidth=1)   # F = 8m
    ax3.plot(F_grid, F_grid / F_MAX_RATIO, "w--", linewidth=1)   # F = 14m
    ax3.set_ylim(3, 6); ax3.set_xlim(20, 80)
    ax3.set_xlabel("Face width F (mm)"); ax3.set_ylabel("Module m (mm)")
    ax3.set_title("Red line: factor of safety = 1.5. White dashed: F = 8m and F = 14m")
    fig3.tight_layout(); fig3.savefig(os.path.join(fig_dir, "day5_design_map.png"), dpi=200)
    print("\nSaved figures to ../figures and results to ../report/parametric_results.csv")