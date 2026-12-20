from fractions import Fraction as F
z=F(1,10000)
e=F(1,1000)
P=F(1,4)-z*z
D=F(55,100)
assert 2*(1+e)*(1+2*e)/P<9
assert 2*(max(F(501,1000)*e,11*z)+z*z)<F(49,1000)**2
k=F(101,1000)
assert (k+2*z)*(e+2*k)<F(21,1000)
R=F(133,100)
assert D*D/(P-F(21,1000))<R
assert D/P<F(23,10) and R*D<F(74,100)
loss=(2-k)/4-z
assert loss>F(474,1000)
assert k+4*z+5*e<F(1065,10000)
assert F(474,1000)-2*R*F(1065,10000)>F(19,100)
assert loss-2*R*(7*z+5*e)>F(45,100)
assert 4*F(19,100)>F(74,100)
assert F(99,100)*F(499,1000)**2/F(251,1000)/(2+5*z)>F(45,100)
assert F(74,100)-F(45,100)*F(19,23)<F(45,100)
assert 3*z/F(45,100)+4*e*z/F(45,100)**2<F(1,100)
print("All rational bounds verified")
