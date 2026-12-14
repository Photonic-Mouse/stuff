# BIS Lab implementation: University Exam Timetable
import numpy as np
import random

POP_SIZE = 30
MAX_ITER = 100
PC = 0.8
PM = 0.1
random.seed(42)
np.random.seed(42)

# Each chromosome contains one value for each decision variable.
NUM_GENES = 25
LOW = 0
HIGH = 10

def fitness(chromosome):
    # Demo objective: move each decision variable toward its required target.
    target = np.array([0.38, 0.77, 1.15, 1.54, 1.92, 2.31, 2.69, 3.08, 3.46, 3.85, 4.23, 4.62, 5.0, 5.38, 5.77, 6.15, 6.54, 6.92, 7.31, 7.69, 8.08, 8.46, 8.85, 9.23, 9.62], dtype=float)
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

print("University Exam Timetable")
print("------------------------------")
print("Best solution:", np.round(best_solution, 2))
print("Fitness:", round(best_fitness, 6))
