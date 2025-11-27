import numpy as np 
a=(-1,503)*(10**(-4))
b=(-2,130)*(10**(-4))
c=252,5
r=8,314
try 
    t=int(input("donne la valeur de t"))
    p=int(input("donne la valeur de p"))
    w=a+b*(np.exp(-c/t))
    z=1+((w*p)/(r*t))
    print(w)
    print(z)
except:
    print("la valeur pas correcte")    