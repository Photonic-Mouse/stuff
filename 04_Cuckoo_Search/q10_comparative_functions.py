"""Comparative Functions: standalone implementation following the submitted pseudocode."""
import random
random.seed(42)
TITLE = "Comparative Functions"

def universal_fitness(max_terms, min_terms, violations=0):
    return (1 + max_terms) / (1 + min_terms + 1000 * violations)

def fit(value):
    values = value if isinstance(value, list) else [value]
    error = sum((float(x) - 0.8) ** 2 for x in values)
    return universal_fitness(max(values), error)

n, pa, iters = 25, .25, 50
nests=[[random.uniform(-10,10)] for _ in range(n)]; best=max(nests,key=fit)[:]
for _ in range(iters):
    i,j=random.randrange(n),random.randrange(n); step=random.gauss(0,1)/max(abs(random.gauss(0,1)),1e-9); new=[nests[i][0]+step]
    if fit(new)>fit(nests[j]): nests[j]=new
    nests.sort(key=fit,reverse=True)
    for k in range(n-int(pa*n),n): nests[k]=[random.uniform(-10,10)]
    if fit(nests[0])>fit(best): best=nests[0][:]
print(TITLE, "\\nBest:", best, "\\nFitness:", fit(best))

