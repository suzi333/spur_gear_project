# ANSYS analysis

ANSYS 2026 R1 Student, Static Structural, 2D plane strain.
Geometry: gear_pair_2D.step (in cad/).

- Material: E = 207,000 MPa, Poisson's ratio 0.3
- Contact: frictionless, two pinion flanks to two gear flanks
- Gear bore: fixed support
- Pinion bore: remote displacement (rotation free) and a moment of 1243 N.mm per mm width
- Mesh (final): 2 mm global, 0.015 mm on contact flanks, 0.1 mm on root fillets, 112,843 nodes
- Results: contact pressure 254.57 MPa, pinion root stress 18.18 MPa
