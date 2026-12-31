"""The fold coin used for all numerical tests of Part 5 (my own choice, rational data).
a=3/5, b=4/5;  Re K' = -g g^T, g=(1,1) => p=q=x=-1;  y=1;  K31 = 1/2 + i, K32 = -1/4 - i, K33 = 1/3.
e = (4,-3)/5.   q_3 by (2.4) = -1/2 e1 e2 y Im(a e1 K31 + b e2 K32)"""
from fractions import Fraction as Fr
p=q=x=-1; y=1
K31=(Fr(1,2),Fr(1)); K32=(Fr(-1,4),Fr(-1)); K33=Fr(1,3)
A,B=Fr(3,5),Fr(4,5)
