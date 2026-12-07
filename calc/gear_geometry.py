import math

def gear_geometry(m, Np, Ng, phi):
    # m in m, phi in degrees. Returns lengths in m.
    d1 = Np * m                              # pinion pitch diameter
    d2 = Ng * m                              # gear pitch diameter
    phi_rad = math.radians(phi)
    cosp = math.cos(phi_rad)
    sinp = math.sin(phi_rad)

    C = (d1 + d2) / 2                        # centre distance
    a = m                                    # addendum
    b = 1.25 * m                             # dedendum

    d1_b = d1 * cosp                         # base circle diameters
    d2_b = d2 * cosp
    d1_o = d1 + 2 * a                        # outside diameters
    d2_o = d2 + 2 * a
    d1_r = d1 - 2 * b                        # root circle diameters
    d2_r = d2 - 2 * b

    r1 = d1 / 2                              # pitch radii
    r2 = d2 / 2
    r1a = r1 + a                             # addendum circle radii
    r2a = r2 + a

    l_approach = math.sqrt(r1a**2 - (r1 * cosp)**2) - r1 * sinp
    l_recess = math.sqrt(r2a**2 - (r2 * cosp)**2) - r2 * sinp
    poc = l_approach + l_recess              # length of path of contact
    aoc = poc / cosp                         # arc of contact
    c_ratio = aoc / (math.pi * m)            # contact ratio

    return {"d1": d1, "d2": d2, "C": C, "a": a, "b": b,
            "d1_b": d1_b, "d2_b": d2_b,
            "d1_o": d1_o, "d2_o": d2_o,
            "d1_r": d1_r, "d2_r": d2_r,
            "c_ratio": c_ratio}

def gear_loads(P, n1, d1, phi):
    # P in W, n1 in rpm, d1 in m (pinion pitch diameter), phi in degrees
    tanp = math.tan(math.radians(phi))
    w = (2 * math.pi * n1) / 60              # angular speed, rad/s
    T = P / w                                # torque on pinion, N.m
    V = math.pi * d1 * n1 / 60               # pitch line velocity, m/s
    W_t = T / (d1 / 2)                       # tangential load, N
    W_r = W_t * tanp                         # radial load, N
    return {"T": T, "V": V, "W_t": W_t, "W_r": W_r}

if __name__ == "__main__":
    # ---- Inputs (SI) ----
    m = 0.004                                # module, m
    Np, Ng = 21, 73                          # teeth
    phi = 20                                 # pressure angle, deg
    P = 7500                                 # power, W
    n1 = 1440                                # pinion speed, rpm
    F = 0.040                                # face width, m (used from Day 2)

    # ---- Calculations ----
    geo = gear_geometry(m, Np, Ng, phi)
    loads = gear_loads(P, n1, geo["d1"], phi)

    # ---- Output ----
    print("GEOMETRY")
    for key in ["d1", "d2", "C", "d1_b", "d2_b", "d1_o", "d2_o", "d1_r", "d2_r"]:
        print(f"{key} = {geo[key] * 1000:.2f} mm")
    print(f"contact ratio = {geo['c_ratio']:.4f}")

    print("\nLOADS")
    print(f"T   = {loads['T']:.2f} N.m")
    print(f"V   = {loads['V']:.2f} m/s")
    print(f"W_t = {loads['W_t']:.1f} N")
    print(f"W_r = {loads['W_r']:.1f} N")
