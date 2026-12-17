import numpy as np
import matplotlib.pyplot as plt

a = 1.5
it =10000

def zipf(k,a,m):
  s = 0
  for j in range (1,m+1):
    s = s + 1/np.power(j,a)
  return 1/np.power(k,a)/s

def passeio_aleatorio(estado):
  if estado == 1:
    return np.random.choice([1,2])
  elif estado == m:
    return np.random.choice([m,m-1])
  else:
    return np.random.choice([estado-1,estado+1])

def metropolis(it,a):
  estado_atual = np.random.randint(1,m+1)
  amostras = [estado_atual]
  for i in range(it):
    estado_proposto = passeio_aleatorio(estado_atual)
    prob = min(1,zipf(estado_proposto,a,m)/zipf(estado_atual,a,m))
    if np.random.uniform(0,1) < prob:
      estado_atual = estado_proposto
    amostras.append(estado_atual)
  return amostras

m=10
amostras = metropolis(it,a)
k = range(1,11)
plt.plot(k,zipf(k,a,10),color='red')
plt.xlabel('x')
plt.ylabel('Probabilidade')
#plt.show()

plt.hist(amostras,density=True)
#plt.xlabel('Termos')
#plt.ylabel('Frequencia')
plt.show()
