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
from brute_force import brute_force, load_grid
from GeneticAlgorithm import genetic_algorithm
from torches import place_torches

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
                torches, operations = brute_force(grid)
                count = len(torches)
                matrix = place_torches(grid, torches)

                # Prints results 
                print("\n")
                print("Torches:", count)
                print("Operations:", operations)
                print("Cave Visual:")
                for row in matrix:
                    print (*row)
                print()

            # Greedy Algorithm
            case 2:

                # Code here...
                    # Calls greedy function to return an int and a matrix
                    # Sets them to named values
                    # Returns the info to the user 
                print("\ntest - 2\n")

            # Genetic Algorithm
            case 3:

                # Calls function, sets values 
                torches, score, history, operations = genetic_algorithm(grid, 200)
                count = len(torches)
                matrix = place_torches(grid, torches)

                # Prints results 
                print("\n")
                print("Torches:", count)
                print("Operations:", operations)
                print("Fitness Score of best solution:", score)
                print("Generation History:")
                for i in history:
                    print(i)
                print("Cave Visual:")
                for row in matrix:
                    print (*row)
                print()

            # Comparison Algorithm
            case 4:

                # Calls brute force function, sets values 
                torches, operations = brute_force(grid)
                count = len(torches)
                matrix = place_torches(grid, torches)


                # Calls greedy function, sets values 
                # Calls genetic function, sets values 
                gen_torches, gen_score, gen_history, gen_operations = genetic_algorithm(grid, 200, generations=100)
                gen_count = len(gen_torches)
                gen_matrix = place_torches(grid, gen_torches)

                """

                # Calls genetic function, sets values 
                torches, operations = genetic(grid)
                count = len(torches)
                matrix = place_torches(grid, torches)
                
                """

                # Code here...
                    # Compares ints to find the smallest value
                    # Returns the optimal result to the user 
                print("\ntest - 4\n")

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