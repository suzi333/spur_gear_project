import math

def gear_geometry(m, Np, Ng, phi):
    d1 = Np * m                              # pinion pitch diameter
    d2 = Ng * m                              # gear pitch diameter
    phi_rad = math.radians(phi)              # uses the phi argument now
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
    c_ratio = aoc / (math.pi * m)

    return {"d1": d1, "d2": d2, "C": C, "a": a, "b": b,
            "d1_b": d1_b, "d2_b": d2_b,
            "d1_o": d1_o, "d2_o": d2_o,
            "d1_r": d1_r, "d2_r": d2_r,
            "c_ratio": c_ratio}

def gear_loads(P , n1 , d1 , phi):
    phirad = math.radians(phi)
    tanp = math.tan(phirad)
    pi = math.pi
    w = (2*pi*n1)/60                                # omega
    T = P/w                                        #Torque on Pinion
    W_t = T/(d1/2)                                 #Tangential Load
    W_r = W_t*tanp
    return {"T" : T ,
            "W_t" : W_t ,
            "W_r" : W_r}

if __name__ == "__main__":
    m, Np, Ng, phi_deg = 0.004, 21, 73, 20  # SI: m in meters
    P, n1, F , phi= 7500, 1440, 0.040 , 20
    geo = gear_geometry(m, Np, Ng, phi_deg)
    loads = gear_loads(P, n1, geo["d1"] , phi)
    print(geo, loads)
