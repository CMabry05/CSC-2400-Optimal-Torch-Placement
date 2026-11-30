**Group Members:** Gillian McCallister, Collin Mabry, Lucas Morgan 

**Class:** CSC 2400-002

**Topic:** Minecraft Optimal Torch Placement 

**Goal:** To maximize light coverage using limited torch placement 

**Input:** An [m x n] matrix area size 

**Output:** Torch Amount 

## 1. Problem
When playing Minecraft, it is important to keep dark areas lit, to prevent monsters from spawning. Caves are one of the darkest places in the game, so they need an immense amount of light to stay safe for the player. The problem with caves, however, is that they vary in size and shape. The player will always have a limited number of torches, but the size of a cave they may explore will always be different. We want to be able to light the entirety of the cave we are exploring, despite having a minimum number of torches. We decided to use certain algorithms to solve this problem and come up with the optimal torch placement depending on the area we give. 

We input an [m x n] matrix to represent our space and fill it with 0s and 1s– 0s representing space covered by blocks and walls, and 1s representing the actual empty space that needs to be lit up. This set up allows us to input any cave layout, even if its shape is complex. Regarding solutions, we just want a layout that lights everything up with the smallest number of torches. However, there will always be an optimal solution, which would be the best-case scenario and therefore the best torch layout. In general, though, we are trying to use the absolute minimum number of torches in the most optimal layout, to light up an inputted area entirely. 

This problem can be compared to a real-world cell tower placement scenario, where maximum coverage is needed using limited transmitters. In the same way, we are trying to find the optimal layout for maximum coverage using minimum torches. 

## 2. Why This Problem?
We as a group all love Minecraft and have experienced the same problem with lighting dark areas; we choose this problem to help solve our issue. We also decided ahead of time that this could be approached with a Greedy Algorithm, which we all wanted more experience in understanding and using. 

Solving this problem efficiently is important because it can save a huge amount of time if done right. If the given area is huge, it will take a while to find the optimal placement, especially using something like a Brute Force Algorithm. Not only will this be a waste of time, but also resources. If the output gives us something like 32 torches, but an optimal solution would have been 10, then we just wasted the resources of 22 torches. In the real world, this would not only be a waste of time but actual money and would be inefficient in both accounts. 
## 
## 3. Brute Force Approach
A brute force algorithm would search through every possible combination of torches until it finds one that properly lights up every space. This would be the most optimal solution, as it would have every space illuminated while using the least possible torches. This method would always find the most optimal solution but would be a slow and inefficient way of doing so.

As the input size increases, the number of possible combinations would also increase, but at a much faster rate. For example, an input with a total area of n would have 2n possible combinations. Since the number of possibilities is growing exponentially, using a brute force algorithm quickly becomes an impractical method for solving this problem. 

The algorithm itself would have to follow this basic plan:

- Start with 1 torch

- Loop through every square to check if the solution is valid

- If it is valid, then this is the optimal solution

- If not, move the torches and try again

- If no combination is found, add another torch and try again.

The significant work here comes from the two loops. There are 2 possible states (with or without a torch) and n total spaces, resulting in 2n possibilities for the entire input area. In addition, the loop at the end checks each space to see if they are lit or not. This gives us a worst-case runtime of .

## 4. Genetic Algorithms
N/A

## 5. Proposed Third Algorithm: Greedy
A Greedy algorithm chooses the locally appealing decision without looking ahead at what would be better overall or going back to change any of the mistakes it made. 

The algorithm would go torch by torch choosing the optimal placement for the next torch to prevent mob spawns in the greatest area. However, it might have to fill small inefficient gaps at the end since greedy algorithms only look at where the current torch should go rather than deciding where it should be placed to prevent the small unlit areas later. 

It differs from a brute force algorithm because it places torches with the most benefit at each step of the algorithm instead of trying every possible combination. So, in the first few iterations the greedy algorithm will be closer to the optimal solution than a brute force approach, but it is not guaranteed that the greedy algorithm will ever actually get the optimal solution.

## 6. Research Question:
How does the size of a Minecraft area affect the efficiency of different algorithms for determining optimal torch placement?

## 7. Experimental Plan:
The algorithms would be tested with many different input sizes and shapes. The algorithms would be compared based on: 

Completion time: How long each algorithm takes to place enough torches to prevent mob spawns in the entire area.

Number of Torches: The number of torches each algorithm used to cover the area.

Operations: The asymptotic notation of each algorithm.

Optimal Solution: How each algorithm’s solution compares to the optimal solution.

## 8. Expected Challenges:
1. Inputs with unusual shapes. Unlike in the original cell tower problem, the light provided by the torches cannot pass through obstacles. This means that only using the radius of torchlight might not always work. There are two potential ways to solve this challenge:

   1. Only use certain inputs that have connected shapes and no dividers/weird edges.

   2. Keep track of which areas are lit up or not using a matrix and updating the matrix based on each torch placement.

This is important because it determines how our problem will be asked and how we design it moving forwards.

1. Like the first challenge, it will be difficult to represent solutions. In addition to the number of torches needed, we will need to track where each one is placed by the algorithms, where the light from each torch spreads to, and how long each algorithm took to produce that solution. These factors are important as we must keep in mind track of all the data we need. We wouldn’t be able to accurately analyze the algorithms without taking this into account first.

## 9. Sources:
Dahal, Binay, "Algorithms for Tower Placement on Terrain" (2018). *UNLV Theses, Dissertations, Professional Papers, and Capstones.* 3237. 	[http://dx.doi.org/10.34917/13568426](http://dx.doi.org/10.34917/13568426)

Cell phone tower placement problem. (n.d.). In *Example for Greedy Algorithm Design and Correctness Proof* [Report]. 	[https://www.cs.toronto.edu/~jepson/csc373/tutNotes/cellTower.pdf](https://www.cs.toronto.edu/~jepson/csc373/tutNotes/cellTower.pdf)

TecnoDigital. (2025, July 1). Brute-force algorithms in programming: what they are, examples, and differences with backtracking. *Informática* *Y Tecnología Digital*. [https://informatecdigital.com/en/brute-force-algorithms/](https://informatecdigital.com/en/brute-force-algorithms/)

GeeksforGeeks. (2026, January 22). Greedy algorithms tutorial. [https://www.geeksforgeeks.org/dsa/greedy-algorithms/](https://www.geeksforgeeks.org/dsa/greedy-algorithms/)

## 10. Group Expectations: 
Our group will meet every Friday from 5pm - 7pm to work on the project. During these sessions, we will discuss challenges, progress, and any questions relating to the project. We will also use this time to decide how to fairly distribute the workload between the group. If anyone can’t make it to a meeting, they will let the group know in advance and the other group members will let them know what happened in their absence. 

We will primarily communicate through Discord. Any conflicts are resolved with Super Smash Brothers, and the winner is right.      

Each group member agrees to:

- Act respectfully

- Communicate when needed

- Complete all designated work to the best of their ability

- Stay on task

- Procrastinate an appropriate amount
