**Autonomous Delivery Agent**

**Project Overview**
This project implements an autonomous delivery agent that navigates a 2D grid-based city. The agent uses various search algorithms to find the most efficient path from a starting point to a destination while accounting for different terrain costs, static obstacles, and dynamic moving obstacles.

The project is structured to compare the performance of different search algorithms and demonstrate the agent's ability to replan its route in a dynamic environment.

**Folder Structure**
> **src/:** Contains the source code for all search algorithms.
> 
> -  A_Star.py: The A* search algorithm.
> 
> -  BreadthFirstSearch.py: The BFS search algorithm.
> 
> - UniformCostSearch.py: The UCS search algorithm.
> 
> **test_maps/:** Stores all the map files for the experiments.
> 
> - small_map.txt
> 
> -  medium_map.txt
> 
> -  large_map.txt
> 
> -  unpredictable_map.txt

**Dynamic Planning Test/:** Contains the dedicated code and logs for the dynamic replanning proof-of-concept.

> -  dynamic_test.py: The simulation program for the dynamic environment.

- **Logs.txt:** The log file of the dynamic replanning simulation.

**Screenshots/:** Contains screenshots of the console output for the static map tests.

**Recordings/:** Contains the video or sequence of screenshots of the dynamic test.

**Report/:** The main project report.

**README.md:** This file.

**How to Run the Algorithms**
To test each algorithm on a different map, you will need to modify the map_filename, start_point, and end_point variables in the if __name__ == "__main__": block of the respective Python file in the src/ directory.

Example: Running BFS on the Medium Map
**Open src/BreadthFirstSearch.py and modify the main block to:**

> if __name__ == "__main__":
>     map_filename = os.path.join('test_maps', 'medium_map.txt')
>     start_point = (0, 0)
>     end_point = (11, 11)
>     
>     loaded_grid = load_grid_from_file(map_filename)
>     
>     if loaded_grid:
>         path, cost, expanded, time_taken = bfs(loaded_grid, start_point, end_point)
> 
>         if path:
>             print("--- BFS Results ---")
>             print("Path found!")
>             print("Path:", path)
>             print("Total Path Cost:", cost)
>             print("Nodes Expanded:", expanded)
>             print("Time Taken:", f"{time_taken:.6f}", "seconds")
>         else:
>             print("No path found.")

**Run the file from the command line:**
python src/BreadthFirstSearch.py

**Dynamic Replanning Proof-of-Concept**

The dynamic replanning proof-of-concept is located in the Dynamic Planning Test/ folder. This simulation program demonstrates the agent's ability to react to unpredictable obstacles.

To run the simulation and generate the log file:

Navigate to the Dynamic Planning Test/ folder in your terminal.

Run the dynamic_test.py file with the following command:

> python dynamic_test.py

The console output will serve as the proof-of-concept log, showing the agent's actions and replanning events. This output should be saved in Dynamic Planning Test/Logs.txt.

**Deliverables**
All required deliverables, including the source code, test maps, a project report, screenshots, and a dynamic test log, are included in this repository.
