from t2d_core import *
for NT in (400, 800, 1600, 3200):
    print("n=3,c=1,y=3: NT =", NT, " transfer =", round(float(EQ_transfer(3, 1, 3, NT=NT, NE=61)), 5), flush=True)
