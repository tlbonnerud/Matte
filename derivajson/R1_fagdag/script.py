import matplotlib.pyplot as plt
import numpy as np


delta_x = 0.01

def f(x):
  return x**3 - 6*x**2 + 9*x +4

def df(x):
  return 3*x**2 -12*x +9

def Kvot(a):
 return (f(a + delta_x) - f(a)) / delta_x

def symKvot(a):
 return (f(a + delta_x) - f(a-delta_x)) / (2*delta_x)


print(df(2), "analytisk derivasjon")
print(Kvot(2), "newtons Kvotient")
print(symKvot(2), "newtons Kvotient")

x_verdier = np.linspace(-10, 10, 200)

y_org = f(x_verdier)

# lager liste med beregnede verdier fra f(x)
y_ana = df (x_verdier)
# lager liste med analytisk beregnede verdier for f'(x)
y_fwd = Kvot (x_verdier) # lager liste med numerisk beregnet med fremoverkvot.
y_swd = symKvot (x_verdier) # lager liste med numerisk beregnet med fremoverkvot.
# plotter selve grafene og gir dem navn


diffANK = y_ana - y_fwd
diffSNK = y_ana - y_swd

feilANK = 0
feilSNK = 0

for i in range (len(diffANK)):
  feilANK += abs(diffANK[i])
  feilSNK += abs(diffSNK[i])

print("delta X = ",delta_x)
print()
print(feilANK, "feil i fremover numerisk")
print()
print(feilSNK, "feil i symetrusk numerisk")
# plt.plot(x_verdier, y_org, label = "Opprinnelig funksjon")
# plt.plot(x_verdier, y_ana, label = "Den analytisk deriverte")
# plt.plot (x_verdier, y_fwd, label = "Num. der. med fremoverkvotient")
# # pynting og info i plot
# plt.legend()
# plt.grid() 
# plt.xlabel('x') 
# plt.ylabel('y')
# plt.ylim(-100,100)
# dxTekst = str(delta_x)
# plt.title('Plot med dx = '+dxTekst) # Tar med dx-verdi i tittelen')
# plt. axhline(y = 0, color = "k")
# plt. axvline(x = 0, color = "k")
# plt.show()
  