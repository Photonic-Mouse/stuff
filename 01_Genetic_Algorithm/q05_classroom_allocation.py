# BIS Lab implementation: College Classroom Allocation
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
HIGH = 10

def fitness(chromosome):
    # Demo objective: move each decision variable toward its required target.
    target = np.array([0.24, 0.49, 0.73, 0.98, 1.22, 1.46, 1.71, 1.95, 2.2, 2.44, 2.68, 2.93, 3.17, 3.41, 3.66, 3.9, 4.15, 4.39, 4.63, 4.88, 5.12, 5.37, 5.61, 5.85, 6.1, 6.34, 6.59, 6.83, 7.07, 7.32, 7.56, 7.8, 8.05, 8.29, 8.54, 8.78, 9.02, 9.27, 9.51, 9.76], dtype=float)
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

print("College Classroom Allocation")
print("------------------------------")
print("Best solution:", np.round(best_solution, 2))
print("Fitness:", round(best_fitness, 6))
