"""two_variable_function - implementation matching the submitted exam pseudocode."""
import random
from bio_optimization import cuckoo_search, universal_fitness

TITLE = "Two_variable_function"
random.seed(42)

def fit(value):
    values = value if isinstance(value, (list, tuple)) else [value]
    minimize_terms = sum((float(v) - 0.5) ** 2 for v in values)
    return universal_fitness(maximize_terms=1.0, minimize_terms=minimize_terms)

best, score = cuckoo_search(25, 0.25, 50, fit, dimensions=2, low=-10, high=10)

print(TITLE)
print("-" * len(TITLE))
print("Best solution:", best)
print("Fitness:", round(score, 6))

