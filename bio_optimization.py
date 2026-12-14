"""Reference implementations matching the exam-guide pseudocode.

All optimizers maximize the universal fitness score:
    fit = (1 + maximize_terms) / (1 + minimize_terms + penalty)
The application scripts provide simple objective functions and call one of
these seven reusable algorithm implementations.
"""
import math
import random


def universal_fitness(maximize_terms=0.0, minimize_terms=0.0, violations=0):
    penalty = 1000.0 * violations
    return (1.0 + maximize_terms) / (1.0 + minimize_terms + penalty)


def _mutate(values, low=0.0, high=1.0):
    child = list(values)
    if child:
        child[random.randrange(len(child))] = random.uniform(low, high)
    return child


def _select(pop, scores):
    a, b = random.sample(range(len(pop)), 2)
    return list(pop[a] if scores[a] >= scores[b] else pop[b])


def genetic_algorithm(n, gens, cr, mr, fitness, gene_len=8, low=0.0, high=1.0):
    pop = [[random.uniform(low, high) for _ in range(gene_len)] for _ in range(n)]
    best = None
    for _ in range(gens):
        scores = [fitness(ind) for ind in pop]
        current = list(pop[max(range(n), key=lambda i: scores[i])])
        if best is None or fitness(current) > fitness(best):
            best = current
        new_pop = []
        while len(new_pop) < n:
            p1, p2 = _select(pop, scores), _select(pop, scores)
            if random.random() < cr and gene_len > 1:
                k = random.randint(1, gene_len - 1)
                c1, c2 = p1[:k] + p2[k:], p2[:k] + p1[k:]
            else:
                c1, c2 = p1, p2
            if random.random() < mr: c1 = _mutate(c1, low, high)
            if random.random() < mr: c2 = _mutate(c2, low, high)
            new_pop.extend((c1, c2))
        pop = new_pop[:n]
    return best, fitness(best)


def particle_swarm(n, iters, w, c1, c2, fitness, dimensions=4, low=0.0, high=1.0):
    pos = [[random.uniform(low, high) for _ in range(dimensions)] for _ in range(n)]
    vel = [[random.uniform(-1, 1) for _ in range(dimensions)] for _ in range(n)]
    pbest = [x[:] for x in pos]
    gbest = max(pbest, key=fitness)[:]
    for _ in range(iters):
        for i in range(n):
            r1, r2 = random.random(), random.random()
            vel[i] = [w * vel[i][d] + c1 * r1 * (pbest[i][d] - pos[i][d]) + c2 * r2 * (gbest[d] - pos[i][d]) for d in range(dimensions)]
            pos[i] = [max(low, min(high, pos[i][d] + vel[i][d])) for d in range(dimensions)]
            if fitness(pos[i]) > fitness(pbest[i]): pbest[i] = pos[i][:]
            if fitness(pos[i]) > fitness(gbest): gbest = pos[i][:]
    return gbest, fitness(gbest)


def ant_colony(dist, ants, iters, alpha, beta, evap):
    n = len(dist); smell = [[1.0 if i != j else 0.0 for j in range(n)] for i in range(n)]
    near = [[0.0 if i == j else 1.0 / dist[i][j] for j in range(n)] for i in range(n)]
    best_path, best_dist = None, float('inf')
    for _ in range(iters):
        paths = []
        for _ in range(ants):
            start = random.randrange(n); path = [start]; unvisited = set(range(n)); unvisited.remove(start)
            while unvisited:
                curr = path[-1]; choices = list(unvisited)
                weights = [(smell[curr][j] ** alpha) * (near[curr][j] ** beta) for j in choices]
                nxt = random.choices(choices, weights=weights)[0]; path.append(nxt); unvisited.remove(nxt)
            path.append(start); d = sum(dist[path[i]][path[i + 1]] for i in range(n)); paths.append((path, d))
            if d < best_dist: best_path, best_dist = path[:], d
        for i in range(n):
            for j in range(n): smell[i][j] *= (1 - evap)
        for path, d in paths:
            for i in range(n):
                a, b = path[i], path[i + 1]; smell[a][b] += 1.0 / max(d, 1e-12)
    return best_path, best_dist


def cuckoo_search(n, pa, iters, fitness, dimensions=2, low=-10.0, high=10.0):
    nests = [[random.uniform(low, high) for _ in range(dimensions)] for _ in range(n)]
    best = max(nests, key=fitness)[:]
    for _ in range(iters):
        i, j = random.randrange(n), random.randrange(n)
        step = random.gauss(0, 1) / max(abs(random.gauss(0, 1)), 1e-9)
        new_nest = [max(low, min(high, nests[i][d] + step * random.gauss(0, 1))) for d in range(dimensions)]
        if fitness(new_nest) > fitness(nests[j]): nests[j] = new_nest
        nests.sort(key=fitness, reverse=True)
        for k in range(int(pa * n), n): nests[k] = [random.uniform(low, high) for _ in range(dimensions)]
        if fitness(nests[0]) > fitness(best): best = nests[0][:]
    return best, fitness(best)


def grey_wolf(n, iters, fitness, dimensions=2, low=0.0, high=1.0):
    wolves = [[random.uniform(low, high) for _ in range(dimensions)] for _ in range(n)]
    alpha = wolves[0]
    for iteration in range(1, iters + 1):
        wolves.sort(key=fitness, reverse=True); alpha, beta, delta = wolves[:3]
        a = 2.0 - iteration * (2.0 / iters)
        updated = []
        for wolf in wolves:
            points = []
            for leader in (alpha, beta, delta):
                A, C = 2 * a * random.random() - a, 2 * random.random()
                points.append([leader[d] - A * abs(C * leader[d] - wolf[d]) for d in range(dimensions)])
            updated.append([max(low, min(high, sum(p[d] for p in points) / 3.0)) for d in range(dimensions)])
        wolves = updated
    alpha = max(wolves, key=fitness); return alpha, fitness(alpha)


def parallel_cellular(rows, cols, iters, fitness, low=0.0, high=1.0):
    grid = [[random.uniform(low, high) for _ in range(cols)] for _ in range(rows)]
    best = max((cell for row in grid for cell in row), key=fitness)
    for _ in range(iters):
        new = [[0.0] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                nbrs = [grid[rr][cc] for rr, cc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)) if 0 <= rr < rows and 0 <= cc < cols]
                best_nbr = max(nbrs, key=fitness) if nbrs else grid[r][c]
                tweak = random.uniform(-0.05, 0.05)
                new[r][c] = grid[r][c] + (0.5 * (best_nbr - grid[r][c]) if fitness(best_nbr) > fitness(grid[r][c]) else 0.0) + tweak
        grid = new; candidate = max((cell for row in grid for cell in row), key=fitness)
        if fitness(candidate) > fitness(best): best = candidate
    return best, fitness(best), grid


def gene_expression(n, gene_len, cr, mr, gens, fit_solution, express, low=0, high=1):
    pop = [[random.randint(low, high) for _ in range(gene_len)] for _ in range(n)]; best_sol = None
    for _ in range(gens):
        scores = [fit_solution(express(seq)) for seq in pop]
        for seq, score in zip(pop, scores):
            sol = express(seq)
            if best_sol is None or score > fit_solution(best_sol): best_sol = sol
        new = []
        while len(new) < n:
            p1, p2 = _select(pop, scores), _select(pop, scores)
            if random.random() < cr and gene_len > 1:
                k = random.randint(1, gene_len - 1); c1, c2 = p1[:k] + p2[k:], p2[:k] + p1[k:]
            else: c1, c2 = p1[:], p2[:]
            if random.random() < mr: c1[random.randrange(gene_len)] = random.randint(low, high)
            if random.random() < mr: c2[random.randrange(gene_len)] = random.randint(low, high)
            new.extend((c1, c2))
        pop = new[:n]
    return best_sol, fit_solution(best_sol)
