"""Genetic Algorithm for a small target-string problem."""

import random
import string

TARGET = "AI"
ALPHABET = string.ascii_uppercase + " "


def random_chromosome():
    return "".join(random.choice(ALPHABET) for _ in TARGET)


def fitness(chromosome):
    return sum(1 for a, b in zip(chromosome, TARGET) if a == b)


def select(population):
    population = sorted(population, key=fitness, reverse=True)
    return random.choice(population[: max(2, len(population) // 2)])


def crossover(parent1, parent2):
    point = random.randrange(1, len(TARGET))
    return parent1[:point] + parent2[point:]


def mutate(chromosome, rate=0.1):
    chars = list(chromosome)
    for i in range(len(chars)):
        if random.random() < rate:
            chars[i] = random.choice(ALPHABET)
    return "".join(chars)


def genetic_algorithm(population_size=20, generations=200):
    population = [random_chromosome() for _ in range(population_size)]
    for generation in range(generations):
        best = max(population, key=fitness)
        if best == TARGET:
            return generation, best
        next_population = [best]
        while len(next_population) < population_size:
            child = crossover(select(population), select(population))
            next_population.append(mutate(child))
        population = next_population
    return generations, max(population, key=fitness)


if __name__ == "__main__":
    random.seed(4)
    print(genetic_algorithm())
