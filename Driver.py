"""

    Filename: Driver.py

    Purpose: The user will run this file with their text file along side it, and this
    program will intake that text file, set it as a matrix, and our algorithm files
    will do the work, depending on which is called. The driver should return an int and 
    a matrix, the int being the optimal decision of the least amount of torches, and
    the matrix being a visual of the placed torches in the cave system. 

    Authors: Gillian, Lucas, Collin 

"""

# Imports
import sys
import time
from src.brute_force import brute_force, load_grid
from src.greedy import greedy, load_grid
from src.GeneticAlgorithm import genetic_algorithm
from torches import place_torches

# Compare function for case 4
def compare_function(counts, operations):

    # Assume first algorithm is best 
    best = 0

    # Compare all algorithms against eachother 
    for i in range(1, len(counts)):

        # Instance where fewer torches in the final solution
        if counts[i] < counts[best]:
            best = i

        # Instance where torches are the same, so must compare operations 
        elif counts[i] == counts[best]:
            if operations[i] < operations[best]:
                best = i

    # Return the best 
    return best

# Main function
def main():

    # Welcome output 
    print("\nWelcome to Optimal Torch Placement!\n")

    # Load the cave once for reuse 
    grid = load_grid(sys.argv[1])

    # User input variable 
    user_input = 0

    # Menu loop
    while True:

        # Initial menu 
        print("1. Brute Force Algoritm")
        print("2. Greedy Algorithm")
        print("3. Genetic Algorithm")
        print("4. Compare Algorithms")
        print("5. Quit\n")

        # User input
        try:
            user_input = int(input("Please choose an option: "))

        except ValueError:
            user_input = 0

        # Ensuring proper input 
        while user_input < 1 or user_input > 5:

            # Invalid input prompt + clear input
            try:
                user_input = int(input("\nPlease enter a valid input: "))

            except ValueError:
                user_input = 0

        # Switch statement 
        match user_input:

            # Brute Force Algorithm
            case 1:

                # Calls function, sets values 
                start = time.perf_counter()
                torches, operations = brute_force(grid)
                runtime = time.perf_counter() - start
                count = len(torches)
                matrix = place_torches(grid, torches)

                # Prints results 
                print("\n")
                print("Torches:", count)
                print("Runtime:", runtime)
                print("Operations:", operations)
                print("Cave Visual:")
                for row in matrix:
                    print (*row)
                print()

            # Greedy Algorithm
            case 2:

                #Calls the function and sets values
                start = time.perf_counter()
                greedy_torches, greedy_operations = greedy(grid)
                runtime = time.perf_counter() - start
                count = len(greedy_torches)
                greedy_matrix = place_torches(grid, greedy_torches)

                # Prints results 
                print("\n")
                print("Torches:", count)
                print("Runtime:", runtime)
                print("Operations:", greedy_operations)
                print("Cave Visual:")
                for row in greedy_matrix:
                    print (*row)
                print()

            # Genetic Algorithm
            case 3:

                # Calls function, sets values 
                start = time.perf_counter()
                torches, score, history, operations = genetic_algorithm(grid, 200)
                runtime = time.perf_counter() - start
                count = len(torches)
                matrix = place_torches(grid, torches)

                # Prints results 
                print("\n")
                print("Torches:", count)
                print("Runtime:", runtime)
                print("Operations:", operations)
                print("Fitness Score of Best Solution:", score)
                print("Generation History:")
                for i in history:
                    print(i)
                print("Cave Visual:")
                for row in matrix:
                    print (*row)
                print()

            # Comparison Algorithm
            case 4:

                # One entry per algorithm
                names = []
                counts = []
                operations_list = []
                matrices = []
                runtimes = []

                # Calls brute force function, sets values
                start = time.perf_counter() 
                torches, operations = brute_force(grid)
                runtime = time.perf_counter() - start
                names.append("Brute Force")
                counts.append(len(torches))
                operations_list.append(operations)
                matrices.append(place_torches(grid, torches))
                runtimes.append(runtime)

                # Calls genetic function, sets values 
                start = time.perf_counter() 
                gen_torches, gen_score, gen_history, gen_operations = genetic_algorithm(grid, 200)
                gen_runtime = time.perf_counter() - start
                gen_count = len(gen_torches)
                gen_matrix = place_torches(grid, gen_torches)
                runtimes.append(gen_runtime)

                if not any('0' in row for row in gen_matrix): # Filters not fully lit solutions 
                    names.append("Genetic")
                    counts.append(len(gen_torches))
                    operations_list.append(gen_operations)
                    matrices.append(gen_matrix)

                # Calls greedy function, sets values 
                start = time.perf_counter()
                greedy_torches, greedy_operations = greedy(grid)
                greedy_runtime = time.perf_counter() - start
                names.append("Greedy")
                counts.append(len(greedy_torches))
                operations_list.append(greedy_operations)
                matrices.append(place_torches(grid, greedy_torches))
                runtimes.append(greedy_runtime)

                # Display the best
                best = compare_function(counts, operations_list) 

                # Print results
                print("\n")
                print("Best Algorithm:", names[best])
                print("Torches:", counts[best])
                print("Runtime:", runtimes[best])
                print("Operations:", operations_list[best])
                print("Cave Visual:")
                for row in matrices[best]:
                    print(*row)
                print()

            case _:

                # Quit 
                pass

        if user_input == 5:
            break

    # Says goodbye
    print("\nGoodbye!\n")

# Runs main 
if __name__ == "__main__":
    main()