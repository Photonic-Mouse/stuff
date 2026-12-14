# BIS Lab implementation: Fitness Evaluation and Selection
import numpy as np
import random

NUM_NESTS = 25
MAX_ITER = 100
PA = 0.25
LOW = -10
HIGH = 10
DIM = 2
random.seed(42)
np.random.seed(42)

def objective(x):
    if DIM == 1:
        return x[0]**2 + 4*x[0] + 5
    return np.sum(x**2) + 10

nests=np.random.uniform(LOW,HIGH,(NUM_NESTS,DIM))
fitness=np.array([objective(nest) for nest in nests])
best_index=np.argmin(fitness)
best_nest=nests[best_index].copy()
best_fitness=fitness[best_index]

for iteration in range(MAX_ITER):
    for i in range(NUM_NESTS):
        step=np.random.standard_cauchy(DIM)*0.01
        new_nest=nests[i]+step*(nests[i]-best_nest)
        new_nest=np.clip(new_nest,LOW,HIGH)
        new_fitness=objective(new_nest)
        j=random.randrange(NUM_NESTS)
        if new_fitness<fitness[j]:
            nests[j]=new_nest
            fitness[j]=new_fitness
    number_abandoned=int(PA*NUM_NESTS)
    worst_indices=np.argsort(fitness)[-number_abandoned:]
    for index in worst_indices:
        nests[index]=np.random.uniform(LOW,HIGH,DIM)
        fitness[index]=objective(nests[index])
    best_index=np.argmin(fitness)
    if fitness[best_index]<best_fitness:
        best_nest=nests[best_index].copy()
        best_fitness=fitness[best_index]

print("Fitness Evaluation and Selection")
print("------------------------------")
print("Best nest:",np.round(best_nest,4))
print("Minimum fitness:",round(float(best_fitness),6))
