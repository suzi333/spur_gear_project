Bending and Contact Stress analysis of Spur gair pair :

Geometry Calculation Manual results :
1)Pitch diameter: d = m·N 
    d1 = 84 mm (diameter of pinion) , d2 = 292 mm (diameter of gear)
2)Center distance: C = (d₁ + d₂)/2
    C = 188 mm
3)Addendum a = m, dedendum b = 1.25m
    a = 4mm  , b = 5mm
4)base circle diameter d_b = d·cos φ
    d1b = 78.9mm  , d2b = 274.39 mm
5)Outside Diameter d_o = d + 2m
    d1o = 92 mm  , d2o = 300 mm 
6)Root Diameter d_r = d - 2.5m
    d1r = 74 mm   , d2r = 282mm
7)Pitch line velocity: V = pi·d1·n1 / 60
    V = 6.33m/s
8)Contact Ratio : C.R =  √(r_o1² − r_b1²) + √(r_o2² − r_b2²) − C*sin phi] / (pi*m*cos phi)
    C.R = 1.6913


Load Calculation Manual results :
1)Torque on pinion: T = P / ω
    T = 49.735N.m
2)Tangential load: W_t = T / r1 = 2T / d1
    W_t = 1184.16N
3)Radial load: W_r = W_t * tan phi
    W_r = 431.001N

Design Inputs and why i took them:

1)Power - 7.5kW , 1440 rpm  as it is the standered rated power and 1440 rpm is what motor runs in 50hz in India
2)Np = 21 as it prevents undercutting and gear ratio as 3.5 to be more economical and for goodresults
3)phi = 20  , generally pressure angle is assumed 20 degrees in standered books 
4)m = 4mm , if i had taken lower then it may result in higher bending stress , insuffucient strength bending on loading , if 5-6 then it may have been more heavy 
and more capacity then necessary
5)Face width = 10m = 40mm , as 8m < F < 12 m to be in the middle ground and for easy calculations 
6)Material : ALSI 4140 Q & T for both gears , because of its High tensile Strength , Good Toughness , Good Hardenebility
7)Hardness : 300HB (Brinnel Hardness )

Stress Calculation Manual results

Cycles and dynamic factor

1)Load cycles: N = n1 * 60 * hours
    N = 8.64 × 10^8 cycles (10,000 hours at 1440 rpm)
2)AGMA dynamic factor: B = 0.25(12 − Qv)^(2/3), A = 50 + 56(1 − B), Kv = ((A + √(200V)) / A)^B
    B = 0.731, A = 65.1, Kv = 1.376 (Qv = 7, V = 6.33 m/s)

Bending stress: 

3) Lewis bending stress: sigm   sigma_l = Wt / (F * m * Y)
    Y = 0.326 (for 21 teeth, 20degree full depth), sigma_l = 22.7 MPa
4) Lewis with Barth velocity factor: sigma_l = Wt / (Kv_barth * F * m * Y), Kv_barth = 3.05 / (3.05 + V)
    Kv_barth = 0.325, sigma_l = 69.8 MPa
5) AGMA bending stress: sigma_b = Wt * Ko * Kv * Ks * Km * KB / (F *m * J)
    Ko = 1.0, Ks = 1.0, Km = 1.3, KB = 1.0, J = 0.335
    sigma_b = 39.5 MPa 

Contact stress: 

6) Radii of curvature at the pitch point: rho = (d * sin phi) / 2
    rho_1 = 14.36 mm, rho_2 = 49.93 mm
7) Hertz contact stress: sigma_H = sqrt([ (w/pi) * (1/rho_1 + 1/rho_2) / ((1−ν1^2)/E1 + (1−ν2^2)/E2) ]), with w = Wt / (F * cos phi)
    E = 207 GPa, ν = 0.3, sigma_H = 319.8 MPa, contact half-width b = 0.063 mm
8) Elastic coefficient: Cp = sqrt( E / (2*pi(1 − ν^2)) )
    Cp = 190.3 MPa^(1/2)
9) Pitting geometry factor: I = (cos phi · sin phi / 2) · (mG / (mG + 1)), mG = 73/21 = 3.476
    I = 0.1248
10) AGMA contact stress: sigma_c = Cp * sqrt[ Wt * Ko * Kv * Ks * Km *Cf / (d1 * F *I) ]
    Cf = 1.0, σc = 427.6 MPa


Strengths and factors of safety:

11) Allowable stresses (AGMA grade 1, through-hardened steel, HB = 300): St = 0.533*HB + 88.3, Sc = 2.22*HB + 200
    St = 248.2 MPa, Sc = 866.0 MPa
12) Life factors at 8.64 × 10^8 cycles: YN = 0.94, ZN = 0.90
    Other factors: KT = 1.0, KR = 1.0 (0.99 reliability), CH = 1.0
13) Bending factor of safety: SF = (St * YN / (KT * KR)) / sigma_b
    SF = 5.90
14) Pitting factor of safety: SH = (Sc * ZN * CH / (KT * KR)) / sigma_c
    SH = 1.82

Design decisions and why I took them
Quality number Qv = 7. This is a typical commercial grade for cut and finished gears. A ground gear would be a higher Qv with a smaller Kv,
but that isn't realistic for a student design with a standard reducer.Design life of 10,000 hours. That's about 4 to 5 years of
a single shift without much downtime, which is a normal industrial life for a general reducer. It gives 8.64 * 10^8 pinion cycles and sets the life factors.
Overload factor Ko = 1.00. I'm treating this as a uniform load . by driving and driven machine table Uniform 1.0, light shock 1.25, moderate shock 1.5.
Load distribution factor Km = 1.3 . This comes from my face width of 40 mm and the way the gears are mounted. 
The equatons come from Budynas, R. G. Shigley's Mechanical Engineering Design Textbook
Material strength: AGMA grade 1 at 300 HB. Grade 1 is the conservative choice, so the strength values aren't too optimistic.
Both gears use the same steel, so the hardness ratio factor is 1.0. Reliability 0.99, temperature below 120 degree C. Both give a factor of 1.0,
so they don't change the result but I note them for completeness.
Which safety factor definition I'm using. Contact stress scales with the square root of load and bending stress scales linearly.
So I apply the 1.5 target directly to SF and SH as defined above and say so in the report. Lewis against AGMA bending.
Plain Lewis ignores dynamic effects. Barth's correction multiplies the load by about 3, which is an old, very conservative approach. 
AGMA's Kv of 1.38 reflects a quality 7 gear. The three numbers differ because they make different assumptions, not because any of them is wrong



CAD MODEL OF THE GEAR PAIR :

The pinion (m = 4 mm, 21 teeth, 20° pressure angle) was modelled in SolidWorks 2026
1. Sketched the base (78.934 mm), root (74 mm), pitch (84 mm) and outside (92 mm) circles.
2. Created one involute flank with an Equation Driven Curve (parametric):
    x = 39.467 (cos t + t sin t), y = 39.467 (sin t − t cos t), t = 0 to 0.599
3. Mirrored the flank to give a tooth thickness of 6.283 mm at the pitch circle.
4. Closed the profile, added 1.2 mm root fillets and extruded 40 mm.
5. Patterned the tooth 21 times and cut the 30 mm bore.
The gear pair assembly used for analysis was created . It has true involute flanks, simplified circular R1.2 fillets, zero backlash and a 188 mm centre distance.

Finite element model

Software: ANSYS 2026 R1 Student, Static Structural, 2D plane strain.

Why 2D plane strain: the load and geometry are uniform across the 40 mm face width, which is large compared with the 4 mm module. 
A 2D section therefore represents the mid-face stress state and allows a much finer mesh within the Student limit. It does not capture end effects
or uneven load across the face.

Contact:
Frictionless surface contact between the pinion lower flanks (contact) and gear upper flanks (target) of two tooth pairs.
The automatic bonded contact was deleted. Settings: Augmented Lagrange, asymmetric behaviour, Adjust to Touch, stiffness updated each iteration.

Boundary conditions and load
Location	            Condition
Gear bore	            Fixed Support
Pinion bore	            Remote Displacement: X = 0, Y = 0, Rz free
Pinion bore	            Moment 1243 N·mm per mm of depth, counter-clockwise

Analysis settings: auto time stepping, 10 initial and minimum substeps, 50 maximum, large deflection on

Mesh :

Quadratic, quadrilateral-dominant elements: 2 mm global size, 0.5 mm on the loaded flanks, 
0.3 mm on the loaded-side root fillets. 59,281 nodes and 19,197 elements.

TEST SOLVE AND VERIFICATION:

Reaction at gear bore	    ANSYS	    Hand	    Error
Force X (N)	                10.774	    10.775	    < 0.1%
Force Y (N)	                29.594	    29.605	    < 0.1%
Moment Z (N·mm)	            4320.8	    4320.9	    < 0.1%

Forces and moments are per mm of face width. The agreement confirms that the applied torque is transmitted correctly through the contact. 
Two tooth pairs are in contact, consistent with the contact ratio of 1.69.

Limitations and next steps: 

Stresses are not reported yet. The 0.5 mm flank elements are much larger than the Hertz contact width of about 0.126 mm. Next steps are local contact refinement,
a mesh convergence study, comparison of FEA with hand calculations, and the module and face width study.

FEA results and comparison with hand calculations:

Model setup;
The gear pair was analysed in ANSYS 2026 R1 Student (Static Structural) as a 2D plane strain model, with a material of E = 207,000 MPa and Poisson's ratio 0.3.
A frictionless contact was defined between two pinion flanks and the two mating gear flanks. The gear bore was fixed. The pinion bore was held in X and Y, left free to rotate,
and loaded with a moment of 1243 N·mm, which is the pinion torque per millimetre of face width.

Load check:

The reaction at the gear bore was checked against the hand calculation.

Component (N/mm)	    Hand	    FEA
X	                    10.78	    10.774
Y	                    29.61	    29.595
Total	                31.51	    31.496

The difference in the total is below 0.1%, so the torque and supports are behaving as intended.

Mesh convergence

Run	Flank element size (mm)	    Nodes	    Max contact pressure (MPa)	    Change
1	    0.30	                58,809	            58.10	
2	    0.08	                69,368	            213.85	                +268%
3	    0.04	                80,711	            238.48	                +11.5%
4	    0.02	                107,021	            252.16	                +5.7%
5	    0.015	                112,843	            254.57	                +0.96%

The last two runs differ by less than 1%, so I took 254.57 MPa as the converged contact pressure.
The first mesh was far too coarse to capture a contact patch this narrow (the Hertz half-width is about 0.063 mm). 
In runs 1 to 4 the same element size was used on the flanks and the root fillets. In run 5 the fillets were set to
0.1 mm to stay within the node limit of the student licence.

Comparison with hand calculations
Quantity (MPa)	    Hand	                                FEA	            Difference
Contact pressure	319.8 (Hertz)	                        254.57	            -20.4%
Pinion root stress	22.1 (AGMA without Kv and Km)	        18.18	            -17.7%

The hand values are compared without the dynamic and load distribution factors, because a static 2D analysis does not include those effects.
The root stress is the maximum principal stress on the tension side fillet of the pinion.

Both FEA values are lower than the hand values. The main reason I expect is load sharing. The hand calculation puts the whole load on one pair of teeth,
while the contact status in ANSYS shows two pairs touching. The second contact is very small and sits at a pinion tooth tip, and I did not measure how the load splits between the pairs. 
The root stress is also affected by the load position and by the fillet shape, which differ from what the AGMA J factor assumes.

