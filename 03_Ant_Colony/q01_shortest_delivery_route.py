"""Shortest Delivery Route: standalone implementation following the submitted pseudocode."""
import random
random.seed(42)
TITLE = "Shortest Delivery Route"

def universal_fitness(max_terms, min_terms, violations=0):
    return (1 + max_terms) / (1 + min_terms + 1000 * violations)

def fit(value):
    values = value if isinstance(value, list) else [value]
    error = sum((float(x) - 0.8) ** 2 for x in values)
    return universal_fitness(max(values), error)

cities, ants, iters, alpha, beta, evap = 8, 20, 50, 1.0, 3.0, 0.5
dist = [[0 if i==j else abs(i-j)+1 for j in range(cities)] for i in range(cities)]; smell = [[1.0]*cities for _ in range(cities)]; near = [[0 if i==j else 1/dist[i][j] for j in range(cities)] for i in range(cities)]
best_path, best_dist = None, float('inf')
for _ in range(iters):
    paths=[]
    for _ in range(ants):
        start=random.randrange(cities); path=[start]; unvisited=set(range(cities)); unvisited.remove(start)
        while unvisited:
            cur=path[-1]; choices=list(unvisited); weights=[smell[cur][j]**alpha*near[cur][j]**beta for j in choices]; nxt=random.choices(choices,weights=weights)[0]; path.append(nxt); unvisited.remove(nxt)
        path.append(start); d=sum(dist[path[i]][path[i+1]] for i in range(cities)); paths.append((path,d))
        if d<best_dist: best_path,best_dist=path[:],d
    for i in range(cities):
        for j in range(cities): smell[i][j]*=(1-evap)
    for path,d in paths:
        for i in range(cities): smell[path[i]][path[i+1]] += 1/d
print(TITLE, "\\nBest path:", best_path, "\\nDistance:", best_dist)

