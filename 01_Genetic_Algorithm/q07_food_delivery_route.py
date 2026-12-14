# BIS Lab implementation: Food Delivery Route
import numpy as np
import random

NUM_VEHICLES = 2
NUM_CUSTOMERS = 8
POP_SIZE = 30
MAX_ITER = 100
PC = 0.8
PM = 0.1
random.seed(42)
np.random.seed(42)

locations = [(0,0),(2,3),(5,4),(1,7),(6,8),(8,2),(9,6),(4,9),(7,5)]
customers = list(range(1, NUM_CUSTOMERS + 1))

def distance(a,b):
    x1,y1=locations[a]; x2,y2=locations[b]
    return np.sqrt((x2-x1)**2+(y2-y1)**2)

def create_routes(chromosome):
    return [[0]+chromosome[:4]+[0], [0]+chromosome[4:]+[0]]

def total_distance(chromosome):
    return sum(distance(route[i],route[i+1]) for route in create_routes(chromosome) for i in range(len(route)-1))

def fitness(chromosome):
    return 1/(1+total_distance(chromosome))

population=[random.sample(customers,NUM_CUSTOMERS) for _ in range(POP_SIZE)]
best_route=None; best_fitness=-1
for iteration in range(MAX_ITER):
    population.sort(key=fitness,reverse=True)
    if fitness(population[0])>best_fitness:
        best_fitness=fitness(population[0]); best_route=population[0].copy()
    new_population=[best_route.copy()]
    while len(new_population)<POP_SIZE:
        p1,p2=random.sample(population[:15],2)
        child=p1.copy()
        if random.random()<PC:
            a,b=sorted(random.sample(range(NUM_CUSTOMERS),2))
            child=[None]*NUM_CUSTOMERS
            child[a:b+1]=p1[a:b+1]
            remaining=[x for x in p2 if x not in child]
            j=0
            for i in range(NUM_CUSTOMERS):
                if child[i] is None:
                    child[i]=remaining[j]; j+=1
        if random.random()<PM:
            a,b=random.sample(range(NUM_CUSTOMERS),2)
            child[a],child[b]=child[b],child[a]
        new_population.append(child)
    population=new_population

routes=create_routes(best_route)
print("FOOD DELIVERY ROUTE OPTIMIZATION")
for i,route in enumerate(routes):
    d=sum(distance(route[j],route[j+1]) for j in range(len(route)-1))
    print("Vehicle",i+1,"Route:",route)
    print("Distance:",round(d,2),"km")
print("Minimum Total Distance:",round(total_distance(best_route),2),"km")
