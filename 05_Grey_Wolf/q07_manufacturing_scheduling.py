"""manufacturing_scheduling - implementation matching the submitted exam pseudocode."""
import random
from bio_optimization import grey_wolf, universal_fitness

TITLE = "Manufacturing_scheduling"
random.seed(42)

def fit(value):
    values = value if isinstance(value, (list, tuple)) else [value]
    minimize_terms = sum((float(v) - 0.5) ** 2 for v in values)
    return universal_fitness(maximize_terms=1.0, minimize_terms=minimize_terms)

best, score = grey_wolf(25, 50, fit, dimensions=4)

print(TITLE)
print("-" * len(TITLE))
print("Best solution:", best)
print("Fitness:", round(score, 6))

