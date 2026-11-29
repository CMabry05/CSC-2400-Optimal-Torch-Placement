"""
    Filename: GeneticAlgorithm.py

    This algoithm finds solutions by comparing and mixing randomly generated solutions to the Torch Placement problem.

    In order to determine a solution's fitness we check two things: If all empty spaces are lit up (no 0s left in the matrix), and the number of torches used (# of 'T's in the matrix)

    An optimal solution is one with no unlit spaces that uses the minimum amount of torches
"""

from Testing_Code import torches
import random

random.seed(100)

def create_solution(matrix, percentage):
    """
    This function creates a random solution for the genetic algorithm to start with.

    matrix is the empty input matrix
    percentage is the chance of placing torches so it can vary

    This function returns a copy of the original matrix with the modifications made by place_torches
    """

    torch_locations = []

    # Loops through the matrix, i is the row and j is the column
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == "0" and random.random() < percentage:
                torch_locations.append((i,j))

    # Return torch locations for that solution
    return torch_locations

def fitness_function(matrix, torch_list, weight):
    """
    matrix is the starting matrix
    torche_list is the list of where torches are to be applied to said matrix
    weight is the total number of non wall tiles in the matrix

    returns the fitness score (int) of the solution
    In this setup a lower fitness score is better
    """

    # Create variables
    built_matrix = torches.place_torches(matrix, torch_list)
    dark_counter = 0
    torch_counter = 0

    # Loop through and count how many dark spaces and torches are present
    for i in range(len(built_matrix)):
        for j in range(len(built_matrix[0])):
            if built_matrix[i][j] == "0":
                dark_counter += 1
            elif built_matrix[i][j] == "T":
                torch_counter += 1

    # Return the result of the fitness function
    # Since all tiles need to be lit, each dark tile is multiplied by the total number of avaliable spots (weight). This ensures that 1 dark tile has a larger impact than a large number of torches
    return dark_counter * weight + torch_counter

def selection(pop_fitness, number):
    """
    Selects individuals and returns the one with the lowest fitness score

    pop_fitness is the list of all solution's fitness scores
    number is the number of individuals taken
    """

    # Create variables
    # Randomly select samples from the fitness list
    selected = random.sample(range(len(pop_fitness)), number)
    lowest = pop_fitness[selected[0]]
    index = selected[0]

    # Compare random samples
    for i in selected:
        if pop_fitness[i] < lowest:
            lowest = pop_fitness[i]
            index = i

    # Return the lowest
    return index

def merge(torch1, torch2):
    """
    Merges two torch sets together

    torch1 is the first set
    torch2 is the second

    returns two children sets
    """
    # Create variables
    temp = []
    set1 = []
    set2 = []

    # Loop through and compare torches, if one torch is present in both sets keep it in both, otherwise store in temp
    for i in torch1:
        if i in torch2:
            set1.append(i)
            set2.append(i)
        else:
            temp.append(i)

    # Do the same for torch 2, except similar torches are already found
    if i in torch2:
        if i not in torch1:
            temp.append(i)

    # Loop through every torch that appears once, split it up randomly between the child sets
    for i in temp:
        if random.random() < 0.5:
            set1.append(i)
        else:
            set2.append(i)

    # Return child sets
    return set1, set2

def mutate(matrix, torch_list):
    """
    Mutates given torch list randomly

    matrix is the base matrix
    torch_list is the list of torches for one specific solution

    returns the mutated copy of the torch list
    """
    # Select a random mutation, 1 for adding a torch, 2 for removing a torch, and 3 for moving a torches location
    mutation = random.randint(1, 3)
    built_matrix = torches.place_torches(matrix, torch_list)
    mutated_list = list(torch_list)

    # Can't remove or move from an empty list, so force an add instead
    if not mutated_list:
        mutation = 1

    match mutation:
        # Add a new torch
        case 1:
            while True:
                x = random.randrange(len(matrix))
                y = random.randrange(len(matrix[0]))
                if built_matrix[x][y] != "T" and built_matrix[x][y] != "x":
                    mutated_list.append((x, y))
                    break

        # Remove a random torch
        case 2:
            mutated_list.pop(random.randrange(len(mutated_list)))

        # Remove and replace an existing torch
        case 3:
            mutated_list.pop(random.randrange(len(mutated_list)))
            while True:
                x = random.randrange(len(matrix))
                y = random.randrange(len(matrix[0]))
                if built_matrix[x][y] != "T" and built_matrix[x][y] != "x":
                    mutated_list.append((x, y))
                    break

    return mutated_list


def genetic_algorithm(matrix, pop_size):
    """
    Main algorithm function

    matrix is the given matrix of the cave layout
    population_size is the number of samples generated for the algorithm to use
    """

    # Create Variables
    population = []
    fitness_scores = []
    best_scores = []

    # Numbers to alter the accuracy and settings of the algorithm
    weight = 1
    generations = 3
    evaluations = 0
    crossover_rate = 0.8
    mutation_rate = 0.05
    selection_size = 3
    elite_count = 2
    p_low = 0.01
    p_high = 0.05
    seed = None

    random.seed(seed)

    # Find the weight
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] != "x":
                weight += 1

    # Creates sample solutions based on parameters
    for i in range(pop_size):
        population.append(create_solution(matrix, random.uniform(p_low, p_high)))

    # Generates starting fitness score list
    for i in range(len(population)):
        fitness_scores.append(fitness_function(matrix, population[i], weight))
        evaluations += 1

    # Find the best solution in the starting population
    best_index = 0
    for i in range(len(fitness_scores)):
        if fitness_scores[i] < fitness_scores[best_index]:
            best_index = i

    best_solution = list(population[best_index])
    best_score = fitness_scores[best_index]

    # Main loop
    for gen in range(generations):

        # Start empty lists for the next generation
        new_population = []
        new_scores = []

        # Find the elites in the current gen
        elite_indexes = []
        for e in range(elite_count):
            lowest_index = -1

            # Find the lowest score that hasn't already been chosen as an elite
            for k in range(len(fitness_scores)):
                if k not in elite_indexes:
                    if lowest_index == -1 or fitness_scores[k] < fitness_scores[lowest_index]:
                        lowest_index = k

            elite_indexes.append(lowest_index)

        # Pass the elites on to the next gen
        for k in range(len(elite_indexes)):
            new_population.append(list(population[elite_indexes[k]]))
            new_scores.append(fitness_scores[elite_indexes[k]])

        # Loop until the new population is full
        while len(new_population) < pop_size:
            index1 = selection(fitness_scores, selection_size)
            index2 = selection(fitness_scores, selection_size)

            # Randomly decide if they will crossover or not
            if random.random() < crossover_rate:
                # on success, merge the two
                child1, child2 = merge(population[index1], population[index2])
            else:
                # on failure, the children are copies of the parents
                child1 = list(population[index1])
                child2 = list(population[index2])

            children = [child1, child2]

            for c in range(len(children)):

                # Randomly decide if it should mutate
                if random.random() < mutation_rate:
                    # on success, mutate the child
                    children[c] = mutate(matrix, children[c])

                # Only add the child if there is still room
                if len(new_population) < pop_size:
                    new_population.append(children[c])
                    new_scores.append(fitness_function(matrix, children[c], weight))
                    evaluations += 1

        # The new generation replaces the old one
        population = new_population
        fitness_scores = new_scores

        # Find the best of this generation
        gen_best_index = 0
        for i in range(len(fitness_scores)):
            if fitness_scores[i] < fitness_scores[gen_best_index]:
                gen_best_index = i

        # Record it, and update the best ever if it's better
        best_scores.append(fitness_scores[gen_best_index])
        if fitness_scores[gen_best_index] < best_score:
            best_score = fitness_scores[gen_best_index]
            best_solution = list(population[gen_best_index])

    return best_solution, best_score, best_scores, evaluations