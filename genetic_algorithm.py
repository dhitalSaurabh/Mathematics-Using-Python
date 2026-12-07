import random

random.seed(42)
POP_SIZE, CHROM_LEN, MUT_RATE, GENERATIONS = 6, 5, 0.1, 8

decode = lambda c: int("".join(map(str, c)), 2)
fitness = lambda c: decode(c) ** 2

def select(pop):
    a, b = random.sample(pop, 2)
    return a if fitness(a) > fitness(b) else b

def crossover(p1, p2):
    pt = random.randint(1, CHROM_LEN - 1)
    return p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]

def mutate(c):
    return [1 - bit if random.random() < MUT_RATE else bit for bit in c]

pop = [[random.randint(0, 1) for _ in range(CHROM_LEN)] for _ in range(POP_SIZE)]
for gen in range(1, GENERATIONS + 1):
    best = max(pop, key=fitness)
    print(f"Gen {gen:02d} | Best: {''.join(map(str, best))} | x={decode(best):2d} | f(x)={fitness(best):3d}")
    next_pop = [best[:]]
    while len(next_pop) < POP_SIZE:
        c1, c2 = crossover(select(pop), select(pop))
        next_pop.extend([mutate(c1), mutate(c2)])
    pop = next_pop[:POP_SIZE]