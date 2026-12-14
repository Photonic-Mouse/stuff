# BIS Lab implementation: Cloud Resource Allocation
import numpy as np
import random

NUM_PARTICLES = 30
MAX_ITER = 100
W = 0.7
C1 = 1.5
C2 = 1.5
DIMENSIONS = 8
LOW = -10
HIGH = 10
random.seed(42)
np.random.seed(42)

def fitness(position):
    target = np.array([1.11, 2.22, 3.33, 4.44, 5.56, 6.67, 7.78, 8.89], dtype=float)
    return np.sum((position - target) ** 2)

positions = np.random.uniform(LOW, HIGH, (NUM_PARTICLES, DIMENSIONS))
velocities = np.random.uniform(-1, 1, (NUM_PARTICLES, DIMENSIONS))
personal_best = positions.copy()
personal_fitness = np.array([fitness(p) for p in positions])
g = np.argmin(personal_fitness)
global_best = personal_best[g].copy()
global_fitness = personal_fitness[g]

for iteration in range(MAX_ITER):
    for i in range(NUM_PARTICLES):
        r1 = np.random.rand(DIMENSIONS)
        r2 = np.random.rand(DIMENSIONS)
        velocities[i] = (W * velocities[i]
                         + C1 * r1 * (personal_best[i] - positions[i])
                         + C2 * r2 * (global_best - positions[i]))
        positions[i] += velocities[i]
        positions[i] = np.clip(positions[i], LOW, HIGH)
        current_fitness = fitness(positions[i])
        if current_fitness < personal_fitness[i]:
            personal_best[i] = positions[i].copy()
            personal_fitness[i] = current_fitness
        if current_fitness < global_fitness:
            global_best = positions[i].copy()
            global_fitness = current_fitness

print("Cloud Resource Allocation")
print("------------------------------")
print("Best solution:", np.round(global_best, 2))
print("Minimum objective:", round(global_fitness, 6))
