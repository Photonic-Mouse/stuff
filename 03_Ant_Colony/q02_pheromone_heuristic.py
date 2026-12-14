# BIS Lab implementation: Pheromone and Heuristic Influence
import numpy as np
import random

NUM_CITIES = 10
NUM_ANTS = 20
MAX_ITER = 100
ALPHA = 1
BETA = 3
EVAPORATION = 0.5
random.seed(42)
np.random.seed(42)

locations = [(round(10*np.cos(2*np.pi*i/NUM_CITIES),2),
              round(10*np.sin(2*np.pi*i/NUM_CITIES),2))
             for i in range(NUM_CITIES)]

def distance(a,b):
    x1,y1=locations[a]; x2,y2=locations[b]
    return np.sqrt((x2-x1)**2+(y2-y1)**2)

distances=np.zeros((NUM_CITIES,NUM_CITIES))
for i in range(NUM_CITIES):
    for j in range(NUM_CITIES):
        if i != j:
            distances[i][j]=distance(i,j)

pheromone=np.ones((NUM_CITIES,NUM_CITIES))
best_route=None
best_distance=float("inf")

for iteration in range(MAX_ITER):
    all_routes=[]
    for ant in range(NUM_ANTS):
        route=[random.randrange(NUM_CITIES)]
        while len(route)<NUM_CITIES:
            current=route[-1]
            unvisited=[city for city in range(NUM_CITIES) if city not in route]
            probabilities=[]
            for city in unvisited:
                value=(pheromone[current][city]**ALPHA)*(1/distances[current][city]**BETA)
                probabilities.append(value)
            probabilities=np.array(probabilities)
            probabilities=probabilities/probabilities.sum()
            next_city=np.random.choice(unvisited,p=probabilities)
            route.append(int(next_city))
        route_distance=sum(distances[route[i]][route[(i+1)%NUM_CITIES]]
                           for i in range(NUM_CITIES))
        all_routes.append((route,route_distance))
        if route_distance<best_distance:
            best_route=route.copy()
            best_distance=route_distance

    pheromone *= (1-EVAPORATION)
    for route,route_distance in all_routes:
        deposit=1/route_distance
        for i in range(NUM_CITIES):
            a=route[i]; b=route[(i+1)%NUM_CITIES]
            pheromone[a][b]+=deposit
            pheromone[b][a]+=deposit

print("Pheromone and Heuristic Influence")
print("------------------------------")
print("Best route:",best_route+[best_route[0]])
print("Minimum distance:",round(best_distance,2))
