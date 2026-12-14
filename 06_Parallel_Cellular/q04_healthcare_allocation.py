# BIS Lab implementation: Healthcare Resource Allocation
import numpy as np
import random

ROWS = 5
COLS = 5
MAX_ITER = 100
DIM = 5
LOW = -10
HIGH = 10
random.seed(42)
np.random.seed(42)

def fitness(cell):
    target=np.array([0.83, 1.67, 2.5, 3.33, 4.17],dtype=float)
    return np.sum((cell-target)**2)

grid=np.random.uniform(LOW,HIGH,(ROWS,COLS,DIM))
for iteration in range(MAX_ITER):
    old_grid=grid.copy()
    for i in range(ROWS):
        for j in range(COLS):
            neighbors=[old_grid[i,j],
                       old_grid[(i-1)%ROWS,j],
                       old_grid[(i+1)%ROWS,j],
                       old_grid[i,(j-1)%COLS],
                       old_grid[i,(j+1)%COLS]]
            best_neighbor=min(neighbors,key=fitness)
            candidate=best_neighbor+np.random.normal(0,0.1,DIM)
            candidate=np.clip(candidate,LOW,HIGH)
            if fitness(candidate)<fitness(old_grid[i,j]):
                grid[i,j]=candidate

cells=grid.reshape(-1,DIM)
best_cell=min(cells,key=fitness)
print("Healthcare Resource Allocation")
print("------------------------------")
print("Best cell state:",np.round(best_cell,3))
print("Fitness:",round(float(fitness(best_cell)),6))
