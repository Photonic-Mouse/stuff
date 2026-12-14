# BIS Lab implementation: Intrusion Detection Feature Selection
import numpy as np
import random

POP_SIZE = 30
MAX_ITER = 100
PC = 0.8
PM = 0.1
random.seed(42)
np.random.seed(42)

# Each chromosome contains one value for each decision variable.
NUM_GENES = 40
LOW = 0
HIGH = 1

def fitness(chromosome):
    # Demo objective: move each decision variable toward its required target.
    target = np.array([0.02, 0.05, 0.07, 0.1, 0.12, 0.15, 0.17, 0.2, 0.22, 0.24, 0.27, 0.29, 0.32, 0.34, 0.37, 0.39, 0.41, 0.44, 0.46, 0.49, 0.51, 0.54, 0.56, 0.59, 0.61, 0.63, 0.66, 0.68, 0.71, 0.73, 0.76, 0.78, 0.8, 0.83, 0.85, 0.88, 0.9, 0.93, 0.95, 0.98], dtype=float)
    error = np.sum((np.array(chromosome, dtype=float) - target) ** 2)
    return 1 / (1 + error)

population = [
    [random.uniform(LOW, HIGH) for _ in range(NUM_GENES)]
    for _ in range(POP_SIZE)
]
best_solution = None
best_fitness = -1

for iteration in range(MAX_ITER):
    population.sort(key=fitness, reverse=True)
    if fitness(population[0]) > best_fitness:
        best_fitness = fitness(population[0])
        best_solution = population[0].copy()

    new_population = [best_solution.copy()]
    while len(new_population) < POP_SIZE:
        p1, p2 = random.sample(population[:15], 2)
        child = p1.copy()
        if random.random() < PC:
            point = random.randint(1, NUM_GENES - 1) if NUM_GENES > 1 else 1
            child = p1[:point] + p2[point:]
        if random.random() < PM:
            gene = random.randrange(NUM_GENES)
            child[gene] = random.uniform(LOW, HIGH)
        new_population.append(child)
    population = new_population

print("Intrusion Detection Feature Selection")
print("------------------------------")
print("Best solution:", np.round(best_solution, 2))
print("Fitness:", round(best_fitness, 6))
