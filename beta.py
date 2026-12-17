import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate as integrar

it = 10000
a = 2
b = 5

def beta(x,a,b): 
  B=integrar.quad(lambda x: np.power(x,a-1)*np.power(1-x,b-1),0.,1.)
  return (1/B[0])*np.power(x,a-1)*np.power(1-x,b-1)

def mh(it,a,b):
  estado = np.random.uniform(0,1)
  am = []
  for i in range(it):
    prox_estado = np.random.uniform(0,1)
    prob_aceito = min(1,beta(prox_estado,a,b) / beta(estado,a,b))
    if np.random.uniform(0,1) < prob_aceito:
      estado = prox_estado
    am.append(estado)
  return np.array(am)

am = mh(it,a,b)
x = np.linspace(0,1,10000)

#plt.plot(x,beta(x,a,b),color='red')
plt.hist(am,density=True)
plt.xlabel('Termos')
plt.ylabel('Frequencia')
#plt.show()

plt.plot(x,beta(x,a,b),color='red')
plt.xlabel('x')
plt.ylabel('Probabilidade')
plt.show()
