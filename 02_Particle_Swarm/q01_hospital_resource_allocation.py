"""hospital_resource_allocation - implementation matching the submitted exam pseudocode."""
import random
from bio_optimization import particle_swarm, universal_fitness

TITLE = "Hospital_resource_allocation"
random.seed(42)

def fit(value):
    values = value if isinstance(value, (list, tuple)) else [value]
    minimize_terms = sum((float(v) - 0.5) ** 2 for v in values)
    return universal_fitness(maximize_terms=1.0, minimize_terms=minimize_terms)

best, score = particle_swarm(30, 50, 0.7, 1.5, 1.5, fit, dimensions=6)

print(TITLE)
print("-" * len(TITLE))
print("Best solution:", best)
print("Fitness:", round(score, 6))

