"""Manufacturing Scheduling: standalone implementation following the submitted pseudocode."""
import random
random.seed(42)
TITLE = "Manufacturing Scheduling"

def universal_fitness(max_terms, min_terms, violations=0):
    return (1 + max_terms) / (1 + min_terms + 1000 * violations)

def fit(value):
    values = value if isinstance(value, list) else [value]
    error = sum((float(x) - 0.8) ** 2 for x in values)
    return universal_fitness(max(values), error)

n, iters=25,50
wolves=[[random.random() for _ in range(4)] for _ in range(n)]
for iteration in range(1,iters+1):
    wolves.sort(key=fit,reverse=True); alpha,beta,delta=wolves[:3]; a=2-iteration*(2/iters); updated=[]
    for wolf in wolves:
        points=[]
        for leader in (alpha,beta,delta):
            A,C=2*a*random.random()-a,2*random.random(); points.append([leader[d]-A*abs(C*leader[d]-wolf[d]) for d in range(4)])
        updated.append([max(0,min(1,sum(p[d] for p in points)/3)) for d in range(4)])
    wolves=updated
alpha=max(wolves,key=fit); print(TITLE,"\\nBest:",alpha,"\\nFitness:",fit(alpha))

