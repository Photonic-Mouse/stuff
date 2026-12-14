"""intrusion_feature_selection - implementation matching the submitted exam pseudocode."""
import random
from bio_optimization import genetic_algorithm, universal_fitness

TITLE = "Intrusion_feature_selection"
random.seed(42)

def fit(value):
    values = value if isinstance(value, (list, tuple)) else [value]
    minimize_terms = sum((float(v) - 0.5) ** 2 for v in values)
    return universal_fitness(maximize_terms=1.0, minimize_terms=minimize_terms)

best, score = genetic_algorithm(30, 50, 0.8, 0.1, fit, gene_len=8)

print(TITLE)
print("-" * len(TITLE))
print("Best solution:", best)
print("Fitness:", round(score, 6))

