import matplotlib.pyplot as plt
import numpy as np


delta_x = 1E-8

def f(x):
  return 5*np.e**(-2*x)

def derivert(a):
 return (f(a + delta_x) - f(a)) / delta_x

def symDerivert(a):
 return (f(a + delta_x) - f(a-delta_x)) / (2*delta_x)


print (derivert(1))
print (symDerivert(1))
# x_verdier = np.linspace(-5, 5, 100)
# y_verdier = f(x_verdier)
# dy_verdier = derivert(x_verdier)

# plt.plot(x_verdier, y_verdier) 
# plt.plot(x_verdier, dy_verdier)
# plt.show()

