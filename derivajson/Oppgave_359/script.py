import matplotlib.pyplot as plt
import numpy as np


delta_x = 1E-8

def f(x):
  return x**2 + 2*x

def derivert(a):
 return (f(a + delta_x) - f(a)) / delta_x

x_verdier = np.linspace(-5, 5, 100)
y_verdier = f(x_verdier)
dy_verdier = derivert(x_verdier)

plt.plot(x_verdier, y_verdier) #fjerner denne for å bare pltte f'. 
plt.plot(x_verdier, dy_verdier)
plt.show()

