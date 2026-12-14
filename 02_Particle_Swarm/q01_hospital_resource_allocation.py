"""Hospital Resource Allocation: standalone implementation following the submitted pseudocode."""
import random
random.seed(42)
TITLE = "Hospital Resource Allocation"

def universal_fitness(max_terms, min_terms, violations=0):
    return (1 + max_terms) / (1 + min_terms + 1000 * violations)

def fit(value):
    values = value if isinstance(value, list) else [value]
    error = sum((float(x) - 0.8) ** 2 for x in values)
    return universal_fitness(max(values), error)

n, iters, w, c1, c2, dimensions = 30, 50, 0.7, 1.5, 1.5, 6
pos = [[random.random() for _ in range(dimensions)] for _ in range(n)]; vel = [[random.uniform(-.1,.1) for _ in range(dimensions)] for _ in range(n)]
pbest = [x[:] for x in pos]; gbest = max(pos, key=fit)[:]
for iteration in range(iters):
    for i in range(n):
        if fit(pos[i]) > fit(pbest[i]): pbest[i] = pos[i][:]
        if fit(pos[i]) > fit(gbest): gbest = pos[i][:]
    for i in range(n):
        r1, r2 = random.random(), random.random()
        for d in range(dimensions):
            vel[i][d] = w*vel[i][d] + c1*r1*(pbest[i][d]-pos[i][d]) + c2*r2*(gbest[d]-pos[i][d]); pos[i][d] = max(0,min(1,pos[i][d]+vel[i][d]))
print(TITLE, "\\nBest:", gbest, "\\nFitness:", fit(gbest))

