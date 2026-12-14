"""shortest_delivery_route - implementation matching the submitted exam pseudocode."""
import random
from bio_optimization import ant_colony, universal_fitness

TITLE = "Shortest_delivery_route"
random.seed(42)

def fit(value):
    values = value if isinstance(value, (list, tuple)) else [value]
    minimize_terms = sum((float(v) - 0.5) ** 2 for v in values)
    return universal_fitness(maximize_terms=1.0, minimize_terms=minimize_terms)

cities = 8
dist = [[0.0 if i == j else abs(i - j) + 1.0 for j in range(cities)] for i in range(cities)]
best, score = ant_colony(dist, 20, 50, 1.0, 3.0, 0.5)

print(TITLE)
print("-" * len(TITLE))
print("Best solution:", best)
print("Fitness:", round(score, 6))

