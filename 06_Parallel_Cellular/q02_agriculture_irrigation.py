"""agriculture_irrigation - implementation matching the submitted exam pseudocode."""
import random
from bio_optimization import parallel_cellular, universal_fitness

TITLE = "Agriculture_irrigation"
random.seed(42)

def fit(value):
    values = value if isinstance(value, (list, tuple)) else [value]
    minimize_terms = sum((float(v) - 0.5) ** 2 for v in values)
    return universal_fitness(maximize_terms=1.0, minimize_terms=minimize_terms)

best, score, grid = parallel_cellular(5, 5, 50, fit)

print(TITLE)
print("-" * len(TITLE))
print("Best solution:", best)
print("Fitness:", round(score, 6))

