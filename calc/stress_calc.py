import math
from gear_calc import gear_geometry, gear_loads

def lewis_stress(Wt, F, m, Y):
    return Wt / (F * m * Y)

def lewis_barth(Wt, F, m, Y, V):
    Kv_barth = 3.05 / (3.05 + V)
    return Wt / (Kv_barth * F * m * Y)

def kv_factor(V, Qv):
    B = 0.25 * (12 - Qv) ** (2 / 3)
    A = 50 + 56 * (1 - B)
    return ((A + math.sqrt(200 * V)) / A) ** B

def agma_bending(Wt, F, m, Ko, Kv, Ks, Km, KB, J):
    return Wt * Ko * Kv * Ks * Km * KB / (F * m * J)

def hertz_contact(Wt, F, d1, d2, phi, E, nu):
    phi_rad = math.radians(phi)
    rho1 = d1 * math.sin(phi_rad) / 2
    rho2 = d2 * math.sin(phi_rad) / 2
    w = Wt / (F * math.cos(phi_rad))                  # normal load per unit length, N/m
    elastic = 2 * (1 - nu ** 2) / E                   # same material for both gears
    p_max = math.sqrt((w / math.pi) * (1 / rho1 + 1 / rho2) / elastic)
    b = 2 * w / (math.pi * p_max)                     # contact half-width
    return {"rho1": rho1, "rho2": rho2, "b": b, "p_max": p_max}

def cp_factor(E, nu):
    return math.sqrt(E / (2 * math.pi * (1 - nu ** 2)))

def geometry_factor_I(phi, Np, Ng):
    phi_rad = math.radians(phi)
    mG = Ng / Np
    return (math.cos(phi_rad) * math.sin(phi_rad) / 2) * (mG / (mG + 1))

def agma_contact(Wt, F, d1, Cp, Ko, Kv, Ks, Km, Cf, I):
    return Cp * math.sqrt(Wt * Ko * Kv * Ks * Km * Cf / (d1 * F * I))

def allowable_strengths(HB, grade):
    if grade == 1:
        St = 0.533 * HB + 88.3                        # MPa
        Sc = 2.22 * HB + 200
    else:
        St = 0.703 * HB + 113
        Sc = 2.41 * HB + 237
    return {"St": St * 1e6, "Sc": Sc * 1e6}

def factors_of_safety(St, Sc, YN, ZN, CH, KT, KR, sigma_b, sigma_c):
    SF = (St * YN / (KT * KR)) / sigma_b              # bending
    SH = (Sc * ZN * CH / (KT * KR)) / sigma_c         # pitting
    return {"SF": SF, "SH": SH}

if __name__ == "__main__":
    m = 0.004
    Np, Ng = 21, 73
    phi = 20                                 # deg
    P = 7500                                 # W
    n1 = 1440                                # rpm
    F = 0.040                                # m

    Qv = 7                                   # AGMA quality number
    hours = 10000                            # design life, h
    cycles = n1 * 60 * hours                 # pinion load cycles
    KR = 1.0                                 # reliability 0.99
    KT = 1.0                                 # temperature < 120 C
    CH = 1.0                                 # same material both gears
    Ks = 1.0                                 # size
    KB = 1.0                                 # solid gear
    Cf = 1.0                                 # surface condition
    grade = 1                                # AGMA grade
    HB = 300
    E = 207e9                                # Pa, steel
    nu = 0.3

    # Values from Textbook Reference: Budynas, R. G. Shigley's Mechanical Engineering Design  
    Y = 0.326     # Lewis form factor
    J = 0.335     # AGMA bending geometry factor
    Km = 1.3     # load distribution:Accurate mountings, minimum deflection, precision gears
    Ko = 1.00    # overload, for uniform is 1
    YN = 0.94     # bending life factor at cycles
    ZN = 0.90    # pitting life factor at cycles

    missing = [k for k, v in {"Y": Y, "J": J, "Km": Km, "Ko": Ko, "YN": YN, "ZN": ZN}.items() if v is None]
    if missing:
        raise SystemExit(f"Fill in these lookup values first: {missing}")

    geo = gear_geometry(m, Np, Ng, phi)
    loads = gear_loads(P, n1, geo["d1"], phi)
    Wt, V = loads["W_t"], loads["V"]

    Kv = kv_factor(V, Qv)
    s_lewis = lewis_stress(Wt, F, m, Y)
    s_lewis_b = lewis_barth(Wt, F, m, Y, V)
    s_b = agma_bending(Wt, F, m, Ko, Kv, Ks, Km, KB, J)

    hz = hertz_contact(Wt, F, geo["d1"], geo["d2"], phi, E, nu)
    Cp = cp_factor(E, nu)
    I = geometry_factor_I(phi, Np, Ng)
    s_c = agma_contact(Wt, F, geo["d1"], Cp, Ko, Kv, Ks, Km, Cf, I)
    s_c_check = agma_contact(Wt, F, geo["d1"], Cp, 1, 1, 1, 1, 1, I)   # all factors = 1

    S = allowable_strengths(HB, grade)
    fos = factors_of_safety(S["St"], S["Sc"], YN, ZN, CH, KT, KR, s_b, s_c)
    
    #outputs
    print(f"cycles = {cycles:.3e}")
    print(f"Kv = {Kv:.3f}   Cp = {Cp / 1e3:.1f} sqrt(MPa)   I = {I:.4f}")
    print("\nBENDING")
    print(f"Lewis          = {s_lewis / 1e6:.1f} MPa")
    print(f"Lewis (Barth)  = {s_lewis_b / 1e6:.1f} MPa")
    print(f"AGMA           = {s_b / 1e6:.1f} MPa")
    print("\nCONTACT")
    print(f"Hertz          = {hz['p_max'] / 1e6:.1f} MPa   (half-width b = {hz['b'] * 1000:.3f} mm)")
    print(f"AGMA, factors=1 = {s_c_check / 1e6:.1f} MPa   (should match Hertz)")
    print(f"AGMA           = {s_c / 1e6:.1f} MPa")
    print("\nSTRENGTH AND SAFETY")
    print(f"St = {S['St'] / 1e6:.1f} MPa   Sc = {S['Sc'] / 1e6:.1f} MPa")
    print(f"SF (bending) = {fos['SF']:.2f}")
    print(f"SH (contact) = {fos['SH']:.2f}")
