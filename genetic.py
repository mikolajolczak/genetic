import math
import random
import sys


def initialize_population(city_list, population_size):
    """
    Initialize a population of chromosomes (possible paths).

    Args:
        city_list (list[tuple]): List of cities represented as coordinates (x, y).
        population_size (int): Number of chromosomes in the population.

    Returns:
        list[list[tuple]]: A list of chromosomes, each a permutation of city_list.
    """
    population = []
    for _ in range(population_size):
        population.append(random.sample(city_list, len(city_list)))
    return population


def calculate_distance(chromosome):
    """
    Calculate the total distance of the path represented by a chromosome.

    Args:
        chromosome (list[tuple]): A sequence of cities (x, y) coordinates.

    Returns:
        float: The total Euclidean distance of the chromosome path.
    """
    total_distance = 0
    for i in range(1, len(chromosome)):
        initial_city = chromosome[i - 1]
        destination_city = chromosome[i]
        # Euclidean distance formula
        distance = math.sqrt(
            pow(initial_city[0] - destination_city[0], 2) +
            pow(initial_city[1] - destination_city[1], 2))
        total_distance += distance
    return total_distance


def is_repeated_city(chromosome):
    """
    Check if a chromosome contains repeated cities.

    Args:
        chromosome (list[tuple]): A sequence of cities.

    Returns:
        bool: True if there are repeated cities, False otherwise.
    """
    unique_cities = list(dict.fromkeys(chromosome))
    return len(chromosome) != len(unique_cities)


def calculate_fitness(chromosome, distance):
    """
    Calculate the fitness of a chromosome.

    Args:
        chromosome (list[tuple]): A sequence of cities.
        distance (float): Precomputed distance of the chromosome path.

    Returns:
        float: Fitness score (1/distance). Invalid chromosomes get minimal fitness.
    """
    if is_repeated_city(chromosome):
        return 1 / sys.float_info.max
    return 1 / float(distance)


def mutation(chromosome, mutation_rate):
    """
    Perform mutation on a chromosome by swapping two cities.

    Args:
        chromosome (list[tuple]): A sequence of cities.
        mutation_rate (float): Probability of mutation.

    Returns:
        list[tuple]: Mutated chromosome.
    """
    mutated_chromosome = chromosome[:]
    if random.random() < mutation_rate:
        random_gene_position_1 = int(random.random() * len(chromosome))
        random_gene_position_2 = int(random.random() * len(chromosome))
        # Swap two cities
        temp = mutated_chromosome[random_gene_position_1]
        mutated_chromosome[random_gene_position_1] = mutated_chromosome[random_gene_position_2]
        mutated_chromosome[random_gene_position_2] = temp
    return mutated_chromosome


def crossover(parent1, parent2, crossover_rate):
    """
    Perform crossover between two parents to generate a child.

    Args:
        parent1 (list[tuple]): First parent chromosome.
        parent2 (list[tuple]): Second parent chromosome.
        crossover_rate (float): Probability of crossover.

    Returns:
        list[tuple]: Child chromosome.
    """
    child = parent1
    if random.random() < crossover_rate:
        random_position = random.randint(1, len(parent1) - 1)
        child = parent1[:random_position] + parent2[random_position:]
    return child


def roulette_selection(population, fitness_values):
    """
    Select individuals using roulette-wheel selection.

    Args:
        population (list[list[tuple]]): Population of chromosomes.
        fitness_values (list[float]): Corresponding fitness values.

    Returns:
        list[list[tuple]]: Selected chromosomes.
    """
    total_fitness = sum(fitness_values)
    probabilities = [fitness / total_fitness for fitness in fitness_values]
    cumulative_probabilities = [sum(probabilities[:i + 1]) for i in range(len(probabilities))]
    selected = []
    for _ in range(len(population)):
        random_number = random.random()
        for i, cumulative_probability in enumerate(cumulative_probabilities):
            if random_number < cumulative_probability:
                selected.append(population[i])
                break
    return selected


def tournament_selection(population, fitness_values, tournament_size=3):
    """
    Select individuals using tournament selection.

    Args:
        population (list[list[tuple]]): Population of chromosomes.
        fitness_values (list[float]): Corresponding fitness values.
        tournament_size (int): Number of participants in each tournament.

    Returns:
        list[list[tuple]]: Selected chromosomes.
    """
    selected = []
    for _ in range(len(population)):
        tournament_participants_indexes = random.sample(range(len(population)), tournament_size)
        tournament_participants = [population[i] for i in tournament_participants_indexes]
        tournament_participants_fitness_values = [fitness_values[i] for i in tournament_participants_indexes]
        max_value_index = tournament_participants_fitness_values.index(max(tournament_participants_fitness_values))
        selected.append(tournament_participants[max_value_index])
    return selected


def genetic_algorithm(population_size, city_list, generations, mutation_rate, crossover_rate,
                       type_of_selection='roulette'):
    """
    Run the Genetic Algorithm for the Traveling Salesman Problem (TSP).

    Args:
        population_size (int): Number of chromosomes.
        city_list (list[tuple]): Cities represented as coordinates.
        generations (int): Number of iterations.
        mutation_rate (float): Mutation probability.
        crossover_rate (float): Crossover probability.
        type_of_selection (str): Selection type ('roulette' or 'tournament').

    Returns:
        float: Best distance found.
    """
    best_distance = sys.float_info.max
    population = initialize_population(city_list, population_size)

    for _ in range(generations):
        distances = [calculate_distance(chromosome) for chromosome in population]
        fitness_values = [calculate_fitness(population[i], distances[i]) for i in range(len(population))]

        # Selection step
        if type_of_selection == 'roulette':
            selected = roulette_selection(population, fitness_values)
        else:
            selected = tournament_selection(population, fitness_values)

        new_population = []
        for i in range(0, population_size):
            random_parent_index = random.randint(0, population_size - 1)
            # Crossover
            child = crossover(selected[i], selected[random_parent_index], crossover_rate)
            # Mutation
            child = mutation(child, mutation_rate)
            new_population.append(child)

        # Succession
        population = new_population
        best_distance_index = fitness_values.index(max(fitness_values))
        if distances[best_distance_index] < best_distance:
            best_distance = distances[best_distance_index]

    return best_distance


def find_best_parameters_roulette(population_sizes, generations_list, mutation_rates, crossover_rates, tries,
                                  city_list):
    """
    Find the best parameters using roulette-wheel selection.
    Tests combinations of population sizes, generations, mutation rates, and crossover rates.

    Args:
        population_sizes (list[int]): Different population sizes to test.
        generations_list (list[int]): Different numbers of generations.
        mutation_rates (list[float]): Mutation probabilities.
        crossover_rates (list[float]): Crossover probabilities.
        tries (int): Number of runs per configuration.
        city_list (list[tuple]): Cities.
    """
    best_mean = sys.float_info.max
    best_population_size = 0
    best_generations = 0
    best_mutation_rate = 0
    best_crossover_rate = 0

    for population_size in population_sizes:
        for generations in generations_list:
            for crossover_rate in crossover_rates:
                for mutation_rate in mutation_rates:
                    mean = 0
                    for _ in range(tries):
                        best_distance = genetic_algorithm(population_size, city_list, generations, mutation_rate,
                                                           crossover_rate)
                        mean += best_distance
                    mean /= tries
                    if mean < best_mean:
                        best_mean = mean
                        best_population_size = population_size
                        best_generations = generations
                        best_mutation_rate = mutation_rate
                        best_crossover_rate = crossover_rate

    print('roulette selection')
    print(f'population size {best_population_size}')
    print(f'generations {best_generations}')
    print(f'mutation_rate {best_mutation_rate}')
    print(f'crossover rate {best_crossover_rate}')
    print(f'best mean {best_mean}')


def find_best_parameters_tournament(population_sizes, generations_list, mutation_rates, crossover_rates, tries,
                                    city_list):
    """
    Find the best parameters using tournament selection.

    Args:
        population_sizes (list[int]): Different population sizes to test.
        generations_list (list[int]): Different numbers of generations.
        mutation_rates (list[float]): Mutation probabilities.
        crossover_rates (list[float]): Crossover probabilities.
        tries (int): Number of runs per configuration.
        city_list (list[tuple]): Cities.
    """
    best_mean = sys.float_info.max
    best_population_size = 0
    best_generations = 0
    best_mutation_rate = 0
    best_crossover_rate = 0

    for population_size in population_sizes:
        for generations in generations_list:
            for crossover_rate in crossover_rates:
                for mutation_rate in mutation_rates:
                    mean = 0
                    for _ in range(tries):
                        best_distance = genetic_algorithm(population_size, city_list, generations, mutation_rate,
                                                           crossover_rate, type_of_selection='tournament')
                        mean += best_distance
                    mean /= tries
                    if mean < best_mean:
                        best_mean = mean
                        best_population_size = population_size
                        best_generations = generations
                        best_mutation_rate = mutation_rate
                        best_crossover_rate = crossover_rate

    print('tournament selection')
    print(f'population size {best_population_size}')
    print(f'generations {best_generations}')
    print(f'mutation_rate {best_mutation_rate}')
    print(f'crossover rate {best_crossover_rate}')
    print(f'best mean {best_mean}')


def analysis_mutation_rate(population_size, generations, mutation_rates, crossover_rate, tries):
    """
    Analyze performance of different mutation rates.

    Args:
        population_size (int): Population size.
        generations (int): Number of generations.
        mutation_rates (list[float]): List of mutation rates to analyze.
        crossover_rate (float): Crossover probability.
        tries (int): Number of runs per configuration.
    """
    for mutation_rate in mutation_rates:
        mean = 0
        for _ in range(tries):
            best_distance = genetic_algorithm(population_size, city_list, generations, mutation_rate,
                                               crossover_rate)
            mean += best_distance
        mean /= tries
        print(f'mutation rate: {mutation_rate} mean {mean}')


if __name__ == '__main__':
    city_list = []
    population_size = 100
    generations = 500
    mutation_rate = 0.5
    crossover_rate = 0.1

    # Example cities (coordinates)
    city_list.append((0, 0))
    city_list.append((1, 3))
    city_list.append((2, 1))
    city_list.append((4, 6))
    city_list.append((5, 2))
    city_list.append((6, 5))
    city_list.append((8, 7))
    city_list.append((9, 4))
    city_list.append((10, 8))
    city_list.append((12, 3))

    tries = 5

    population_sizes = [10, 50, 100, 500]
    generations_list = [10, 50, 100, 500]
    crossover_rates = [0.001, 0.01, 0.1, 0.5]
    mutation_rates = [0.001, 0.01, 0.1, 0.5]

    find_best_parameters_roulette(population_sizes, generations_list, mutation_rates, crossover_rates, tries, city_list)
    find_best_parameters_tournament(population_sizes, generations_list, mutation_rates, crossover_rates, tries,
                                    city_list)

    mutation_rates = [0.5, 0.6, 0.7, 0.8, 0.9]
    analysis_mutation_rate(population_size, generations, mutation_rates, crossover_rate, tries)