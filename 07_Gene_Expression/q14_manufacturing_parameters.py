"""Manufacturing Parameters: standalone implementation following the submitted pseudocode."""
import random
random.seed(42)
TITLE = "Manufacturing Parameters"

def universal_fitness(max_terms, min_terms, violations=0):
    return (1 + max_terms) / (1 + min_terms + 1000 * violations)

def fit(value):
    values = value if isinstance(value, list) else [value]
    error = sum((float(x) - 0.8) ** 2 for x in values)
    return universal_fitness(max(values), error)

n,gene_len,cr,mr,gens=30,8,.8,.1,50
def express(seq): return [gene/10 for gene in seq]
def select(p,s):
    i,j=random.sample(range(len(p)),2); return p[i][:] if s[i]>=s[j] else p[j][:]
pop=[[random.randint(0,10) for _ in range(gene_len)] for _ in range(n)]; best_sol=None
for _ in range(gens):
    scores=[fit(express(seq)) for seq in pop]
    for seq,score in zip(pop,scores):
        sol=express(seq)
        if best_sol is None or score>fit(best_sol): best_sol=sol
    new=[]
    while len(new)<n:
        p1,p2=select(pop,scores),select(pop,scores)
        if random.random()<cr:
            k=random.randint(1,gene_len-1); c1,c2=p1[:k]+p2[k:],p2[:k]+p1[k:]
        else: c1,c2=p1,p2
        if random.random()<mr: c1[random.randrange(gene_len)]=random.randint(0,10)
        if random.random()<mr: c2[random.randrange(gene_len)]=random.randint(0,10)
        new.extend([c1,c2])
    pop=new[:n]
print(TITLE,"\\nBest solution:",best_sol,"\\nFitness:",fit(best_sol))

