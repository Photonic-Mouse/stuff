"""Intrusion Feature Selection: standalone implementation following the submitted pseudocode."""
import random
random.seed(42)
TITLE = "Intrusion Feature Selection"

def universal_fitness(max_terms, min_terms, violations=0):
    return (1 + max_terms) / (1 + min_terms + 1000 * violations)

def fit(value):
    values = value if isinstance(value, list) else [value]
    error = sum((float(x) - 0.8) ** 2 for x in values)
    return universal_fitness(max(values), error)

n, gens, cr, mr = 30, 50, 0.8, 0.1
pop = [[random.uniform(0, 1) for _ in range(8)] for _ in range(n)]
best = None
def select(p, s):
    i, j = random.sample(range(len(p)), 2); return p[i][:] if s[i] >= s[j] else p[j][:]
def mutate(x): x[random.randrange(len(x))] = random.random()
for gen in range(gens):
    scores = [fit(x) for x in pop]; current = pop[max(range(n), key=lambda i: scores[i])][:]
    if best is None or fit(current) > fit(best): best = current
    new = []
    while len(new) < n:
        p1, p2 = select(pop, scores), select(pop, scores)
        if random.random() < cr:
            k = random.randint(1, len(p1)-1); c1, c2 = p1[:k]+p2[k:], p2[:k]+p1[k:]
        else: c1, c2 = p1, p2
        if random.random() < mr: mutate(c1)
        if random.random() < mr: mutate(c2)
        new.extend([c1, c2])
    pop = new[:n]
print(TITLE, "\\nBest:", best, "\\nFitness:", fit(best))

