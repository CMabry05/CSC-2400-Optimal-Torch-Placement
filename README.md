## CSC-2400-Optimal-Torch-Placement

-=-

### Project Overview

Given a Minecraft cave, place torches so that every open cell is lit, using as little torches as possible. The purpose is to light an entire cave to prevent mob spawning, so that the player can mine for resources safely and out of the dark. This is a coverage problem, similar to placing cell towers to cover an area in the real world. The code allows the user to run their cave through brute-force, greedy, or genetic, and it also allows the user to run all three at once and compare the most optimal result. It will return the run-time and amount of torches from the optimal solution, as well as a visual of the now lit cave. The most optimal solution for this problem would be valid in having every cell lit, and have the least amount of torches compared to the others. 

### Team Members

**Collin Mabry:**

* Created the GitHub REPO and shared access 
* Created and tested the Genetic Algorithm 
* Completed portions of the presentation and read-me 
* Created the test files and ran for outputs 

**Gillian McCallister:**

* Created and tested the Driver file 
* Created and tested the Brute-Force Algorithm 
* Completed portions of the presentation and read-me 

**Lucas Morgan:**

* Created and tested the Greedy Algorithm 
* Completed portions of the presentation and read-me 
* Implemented the entire project into Minecraft 

### Algorithms

#### Brute Force

_Explain the algorithm. How does it systematically explore possible solutions?_\
Brute force finds the optimal solution by running through every possible set of torch placements, stopping at the first set that lights the whole cave. Systematically, it explores in two layers: torch count and position. The outer layer checks all sets of one torch, two torches, and so on. The inner layer lists the chosen cells within one size, stepping through them in order. 

#### Genetic Algorithm

_Explain the algorithm. How are the candidate solutions represented and evolved?_\
The genetic algorithm creates a given number of initial matricies, then merges and mutates them in order to create optimal ones. In order to run as efficiently as possible candidate solutions are stored using only their torch locations as tuples (x, y). The fitness function builds the matrices using the starting matrix and the torch placements and adds score for every dark tile and torch in the matrix. The function is weighed so that one dark spot adds more than any number of torches, which ensures that solutions that are not fully lit are rated poorly. In this algorithm the lower the score is the better, as we are trying to find a solution that uses the minimum number of torches. To merge solutions we take the torch list from both and compare them. If they both have a torch on the same location that is an indicator that it is working well, so we keep it and move on. Otherwise torches are split between two newly created children at random. These child matrices have a chance to be mutated, which will randomly add, remove, or move a torch. This process is repeated until the new generation has the same number of solutions as the original population. Finally we do this all again for a given number of generations until we have our best solution as rated by the fitness score.

#### Greedy Algorithm

_Explain the algorithm. What algorithm did you choose for the third choice, and how does it work in your problem?_\
We chose a greedy algorithm as the third algorithm in this problem. A greedy algorithim creates a solution by making locally optimal solutions at each step of the algorithm. Greedy algorithms do not always get the optimal solution in exchange for have a low runtime. For this problem, the greedy algorithm finds a close to optimal solution by choosing the most valuable/optimal placement for a torch and then finding the next most optimal placement after placing the previous. Since we are trying to find the minimum number of torches for an area, a greedy algorithm might not be the best approach to find an optimal solution. Although if you are trying to light a large area before night to prevent monsters from spawning, the greedy algorithm might just be your best choice.

### Building and Running

VSC Terminal:
* py Driver.py tests/test_inputs/med_cave3.txt
* py Driver.py tests/test_inputs/large_cave1.txt
* py Driver.py tests/test_inputs/small_cave5.txt

### Example Input and Output

Input: small_cave2.txt

000000000000\
000000000000\
0000xxxx0000\
0000x00x0000\
0000x00x0000\
000000000000

Output (specifically after selecting compare):

Best Algorithm: Greedy\
Torches: 3\
Runtime: 0.0011835999321192503\
Operations: 250\
Cave Visual:\
1 1 1 1 1 1 1 1 1 1 1 1\
1 1 1 T 1 1 1 1 1 1 1 1\
1 1 1 1 x x x x 1 1 1 1\
1 1 1 1 x 1 1 x 1 1 1 1\
1 1 1 1 x 1 1 x 1 1 1 1\
1 1 1 1 1 1 T 1 1 1 T 1

### Testing

The test inputs used for our algorithms are the txt files included in the REPO. We created 15 tests in all, 5 being smaller caves, 5 being medium caves, and 5 being larger caves. Each cave varied in size and structure, and allowed each algorithm to shine in it's own way depending on the conditions of the cave.

### Experimental Results

We evaluate the algorithms with torch count, operations, and run time. We compare the torch count first by least amount of torches, and if those end up being the same results, we then compare operations by the least amount. By doing this, we find the best solution for placing torches in an empty cave. 

### Generative AI Statement:

Claude.AI was used to create the torches.py file. The torches.py file sets the rules for torches as a functioning object, allowing the algorithms to simply pull functions without worrying about the physics and mechanics. Since torches.py does not involve the algorithms themselves, and is a complex function in itself, we decided to used Claude.AI to generate it. 
