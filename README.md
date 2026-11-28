## CSC-2400-Optimal-Torch-Placement

-=-

### Project Overview

Given a Minecraft cave, place torches so that every open cell is lit, using as little torches as possible. The purpose is to light an entire cave to prevent mob spawning, so that the player can mine for resources safely and out of the dark. This is a coverage problem, similar to placing cell towers to cover an area in the real world. The code allows the user to run their cave through brute-force, greedy, or genetic, and it also allows the user to run all three at once and compare the most optimal result. It will return the run-time and amount of torches from the optimal solution, as well as a visual of the now lit cave. The most optimal solution for this problem would be valid in having every cell lit, and have the least amount of torches compared to the others. 

### Team Members

Collin Mabry: 
    Created the GitHub REPO and shared access 
    Created and tested the Genetic Algorithm 
    Completed portions of the presentation and read-me 

Gillian McCallister:
    Created and tested the Driver file 
    Created and tested the Brute-Force Algorithm 
    Completed portions of the presentation and read-me 

Lucas Morgan:
    Created and tested the Greedy Algorithm 
    Completed portions of the presentation and read-me 
    **(MAYBE!!)** Implemented the entire project into Minecraft 

### Algorithms

#### Brute Force

**Explain the algorithm. How does it systematically explore possible solutions?**
Brute force finds the optimal solution by running through every possible set of torch placements, stopping at the first set that lights the whole cave. Systematically, it explores in two layers: torch count and position. The outer layer checks all sets of one torch, two torches, and so on. The inner layer lists the chosen cells within one size, stepping through them in order. 

#### Genetic Algorithm

**Explain the algorithm. How are the candidate solutions represented and evolved?**

#### Greedy Algorithm

**Explain the algorithm. What algorithm did you choose for the third choice, and how does it work in your problem?**

### Building and Running

**This is what I have been doing...I'm sure it has been different for everyone.** 
VSC Terminal: py Driver.py test1.txt
              py brute_force.py test2.txt 

### Example Input and Output

### Experimental Results

### Generative AI Statement:

Claude.AI was used to create the torches.py file and was used to run intensive testing on all algorithms with generated cave layouts. The torches.py file sets the rules for torches as a functioning object, allowing the algorithms to simply pull functions without worrying about the physics and mechanics. Since torches.py does not involve the alogirthms themselves, and is a complex function in itself, we used Claude.AI to generate it. We also had Claude.AI run intensive testing on all functions just to have a good baseline on our overall results. We have three txt files that we have tested ourselves, but this kind of project requires a lot of testing to get a set solution on optimal runtimes. 
