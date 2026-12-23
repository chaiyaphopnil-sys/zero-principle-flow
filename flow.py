"""Zero Principle: deterministic RC model. Python 3, standard library only.
Run python flow.py > flow.csv
"""
import math
print('slope_ohm_per_s,t_s,R_ohm,D_V,I_A,P_W,heat_J,stored_J')
for b in (-0.15,0,0.15):
    for i in range(501):
        t=i/100
        r=1+b*t
        v=math.exp(-math.log1p(b*t)/b if b else -t)
        stored=v*v/2
        print(b,t,r,v,v/r,v*v/r,0.5-stored,stored,sep=',')
