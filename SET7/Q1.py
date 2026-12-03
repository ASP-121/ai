# SET-7 | Q1: Genetic Algorithm – 8 Queens, 10 random populations

import random

def fitness(board):
    score = 0
    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] != board[j] and abs(board[i] - board[j]) != j - i:
                score += 1
    return score  # Maximum = 28

def show(board):
    for r in range(8):
        print(" ".join("Q" if board[r] == c else "." for c in range(8)))

sample = [0, 4, 7, 5, 2, 6, 1, 3]
# Given sample + 9 randomly generated populations
population = [sample] + [random.sample(range(8), 8) for _ in range(9)]

for generation in range(1000):
    population.sort(key=fitness, reverse=True)
    if fitness(population[0]) == 28:
        break
    new_pop = population[:2]
    while len(new_pop) < 10:
        p1, p2 = random.sample(population[:5], 2)
        cut = random.randint(1, 6)
        child = p1[:cut] + [x for x in p2 if x not in p1[:cut]]
        if random.random() < 0.2:
            a, b = random.sample(range(8), 2)
            child[a], child[b] = child[b], child[a]
        new_pop.append(child)
    population = new_pop

best = max(population, key=fitness)
print("Fitness score:", fitness(best))
print("Positions:", best)
print("Population count: 10")
show(best)
