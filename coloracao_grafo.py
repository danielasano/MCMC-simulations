import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
np.random.seed(123)

def amostrador_gibbs(G, n_cores, iteracoes):
  estados_das_cores = [] #armazena as cores

  #para inicializar as cores aleatoriamente
  cores = {no: np.random.randint(0,n_cores) for no in G.nodes()}
  estados_das_cores.append(cores.copy()) #para armazenar o estado inicial

  for i in range(iteracoes):
    no = np.random.choice(list(G.nodes()))
    cor_atual = cores[no]
    n_conflitos = sum(1 for adj in G.neighbors(no) if cor_atual == cores[adj])  # Soma 1 para cada nó adjacente que possui a mesma cor do nó "atual"
    nova_cor = np.random.randint(0,n_cores)
    n_novos_conflitos =  sum(1 for adj in G.neighbors(no) if nova_cor == cores[adj])
    if n_novos_conflitos < n_conflitos:
      cores[no] = nova_cor
    estados_das_cores.append(cores.copy())
  return estados_das_cores

G = nx.gnp_random_graph(6, 0.75)  #para criar um grafo aleatório
n_cores = 7
iteracoes = 20
estados_das_cores = amostrador_gibbs(G, n_cores, iteracoes)

#para calcular a posicao dos nos para que o grafo nao fique transladando a cada iteracao
posicao = nx.spring_layout(G, seed=42)

plt.figure(figsize=(8,6))
plt.ion()

for estado_das_cores in estados_das_cores:
  plt.clf()
  no_cores = [estado_das_cores[no] for no in G.nodes()]
  nx.draw(G, posicao, with_labels=True, node_color=no_cores, cmap=plt.cm.rainbow, node_size=500)
  plt.pause(0.5)

plt.ioff()
plt.show()
