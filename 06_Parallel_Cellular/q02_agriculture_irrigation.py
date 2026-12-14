"""Agriculture Irrigation: standalone implementation following the submitted pseudocode."""
import random
random.seed(42)
TITLE = "Agriculture Irrigation"

def universal_fitness(max_terms, min_terms, violations=0):
    return (1 + max_terms) / (1 + min_terms + 1000 * violations)

def fit(value):
    values = value if isinstance(value, list) else [value]
    error = sum((float(x) - 0.8) ** 2 for x in values)
    return universal_fitness(max(values), error)

rows,cols,iters=5,5,50
def get_neighbors(g,r,c): return [g[rr][cc] for rr,cc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)) if 0<=rr<rows and 0<=cc<cols]
def rand_tweak(): return random.uniform(-.05,.05)
grid=[[random.random() for _ in range(cols)] for _ in range(rows)]; best_cell=max((x for row in grid for x in row),key=fit)
for _ in range(iters):
    new_grid=[[0.0]*cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            nbrs=get_neighbors(grid,r,c); best_nbr=max(nbrs,key=fit) if nbrs else grid[r][c]
            new_grid[r][c]=grid[r][c]+(0.5*(best_nbr-grid[r][c]) if fit(best_nbr)>fit(grid[r][c]) else 0)+rand_tweak()
    grid=new_grid; curr_best=max((x for row in grid for x in row),key=fit)
    if fit(curr_best)>fit(best_cell): best_cell=curr_best
print(TITLE,"\\nBest cell:",best_cell,"\\nFitness:",fit(best_cell))

