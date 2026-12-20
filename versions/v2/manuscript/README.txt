Extending Newton's tricyclic theorem to prove the second Zagreb spectral radius conjecture of Wang, Newton and Wang
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or pdflatex note.tex twice.
The bibliography is inline. Theorem 1 and both corollaries have written
proofs. Section 5 gives the exact scope of the linked Lean theorem.

Run python3 test.py with assertions enabled. The expected output is 5040.
For q = 0 through 6, each leaf count = 0 through 5, alpha = 1, 2, 3, 5
and t = n^(2*alpha+1)+j with j = 0 through 4, the script constructs the
matrix from edges and compares t^2 det(tI-Z) with t^(n-2) F by exact
fraction-free elimination. F is the two-vertex determinant of Section 4.

Run python3 bounds.py with assertions enabled. The expected output is
All rational bounds verified
This checks selected numerical inequalities in Sections 2 to 4 by exact
fractions. z and e bound 1/n and q/n, P bounds the normalized product
from below, k bounds the proportion of exterior edges, and R bounds the
ratio D^2/(L-||C||). The maximum in the localization estimate uses
10000/n + 1000q/n <= 1. Neither script enumerates all competing graphs.
