# BIS Lab implementation: Sensor Network Optimization
import numpy as np
import random

NUM_WOLVES = 30
MAX_ITER = 100
DIM = 6
LOW = -10
HIGH = 10
random.seed(42)
np.random.seed(42)

def fitness(position):
    target=np.array([0.71, 1.43, 2.14, 2.86, 3.57, 4.29],dtype=float)
    return np.sum((position-target)**2)

wolves=np.random.uniform(LOW,HIGH,(NUM_WOLVES,DIM))
alpha=beta=delta=None
alpha_score=beta_score=delta_score=float("inf")

for iteration in range(MAX_ITER):
    for wolf in wolves:
        score=fitness(wolf)
        if score<alpha_score:
            delta_score=beta_score; delta=beta
            beta_score=alpha_score; beta=alpha
            alpha_score=score; alpha=wolf.copy()
        elif score<beta_score:
            delta_score=beta_score; delta=beta
            beta_score=score; beta=wolf.copy()
        elif score<delta_score:
            delta_score=score; delta=wolf.copy()

    a=2-2*iteration/MAX_ITER
    for i in range(NUM_WOLVES):
        updated=[]
        for leader in [alpha,beta,delta]:
            A=2*a*np.random.rand(DIM)-a
            C=2*np.random.rand(DIM)
            D=np.abs(C*leader-wolves[i])
            updated.append(leader-A*D)
        wolves[i]=np.clip(np.mean(updated,axis=0),LOW,HIGH)

print("Sensor Network Optimization")
print("------------------------------")
print("Alpha wolf solution:",np.round(alpha,3))
print("Minimum fitness:",round(float(alpha_score),6))
