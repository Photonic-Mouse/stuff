# BIS Lab implementation: Course Content Selection
import numpy as np
import random

POP_SIZE = 30
GENES = 20
BITS_PER_GENE = 8
CHROMOSOME_LENGTH = GENES * BITS_PER_GENE
MAX_ITER = 100
MUTATION_RATE = 0.02
random.seed(42)
np.random.seed(42)

LOW = -10
HIGH = 10
target=np.array([0.24, 0.48, 0.71, 0.95, 1.19, 1.43, 1.67, 1.9, 2.14, 2.38, 2.62, 2.86, 3.1, 3.33, 3.57, 3.81, 4.05, 4.29, 4.52, 4.76],dtype=float)

def gene_expression(chromosome):
    values=[]
    for i in range(GENES):
        bits=chromosome[i*BITS_PER_GENE:(i+1)*BITS_PER_GENE]
        number=int("".join(map(str,bits)),2)
        value=LOW+(number/255)*(HIGH-LOW)
        values.append(value)
    return np.array(values)

def fitness(chromosome):
    values=gene_expression(chromosome)
    error=np.sum((values-target)**2)
    return 1/(1+error)

population=np.random.randint(0,2,(POP_SIZE,CHROMOSOME_LENGTH))
best_chromosome=None
best_fitness=-1

for iteration in range(MAX_ITER):
    population=sorted(population,key=fitness,reverse=True)
    if fitness(population[0])>best_fitness:
        best_chromosome=population[0].copy()
        best_fitness=fitness(best_chromosome)
    new_population=[best_chromosome.copy()]
    while len(new_population)<POP_SIZE:
        p1,p2=random.sample(population[:15],2)
        point=random.randint(1,CHROMOSOME_LENGTH-1)
        child=np.concatenate((p1[:point],p2[point:]))
        for i in range(CHROMOSOME_LENGTH):
            if random.random()<MUTATION_RATE:
                child[i]=1-child[i]
        new_population.append(child)
    population=np.array(new_population)

print("Course Content Selection")
print("------------------------------")
print("Best expressed solution:",np.round(gene_expression(best_chromosome),3))
print("Fitness:",round(best_fitness,6))
