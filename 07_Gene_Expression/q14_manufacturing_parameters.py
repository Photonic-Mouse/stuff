"""manufacturing_parameters - implementation matching the submitted exam pseudocode."""
import random
from bio_optimization import gene_expression, universal_fitness

TITLE = "Manufacturing_parameters"
random.seed(42)

def fit(value):
    values = value if isinstance(value, (list, tuple)) else [value]
    minimize_terms = sum((float(v) - 0.5) ** 2 for v in values)
    return universal_fitness(maximize_terms=1.0, minimize_terms=minimize_terms)

def express(seq):
    return [gene / 10.0 for gene in seq]

best, score = gene_expression(30, 8, 0.8, 0.1, 50, fit, express)

print(TITLE)
print("-" * len(TITLE))
print("Best solution:", best)
print("Fitness:", round(score, 6))

