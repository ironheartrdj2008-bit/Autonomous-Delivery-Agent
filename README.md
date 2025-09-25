Autonomous Delivery Agent: Pathfinding Project
This project implements an autonomous delivery agent that navigates a 2D grid city. The agent is designed to find efficient paths while navigating through a variety of terrains, static obstacles, and dynamic moving obstacles.

The project fulfills the requirements of the CSA2001-Fundamentals of AI and ML course by implementing and comparing several pathfinding algorithms and demonstrating an agent's ability to handle dynamic environments.

Project Structure
The project is organized into the following directories:

/src: Contains the Python source code for the core algorithms (BFS, UCS, A*).

/test_maps: Contains all grid map files used for both static and dynamic testing.

/Dynamic Planning Test: Contains the code and output log for the dynamic replanning proof-of-concept.

/screenshots: A dedicated directory for storing screenshots of the agent's behavior.

/recordings: A dedicated directory for storing a screen recording of the agent's demo.

Algorithms Implemented
The following pathfinding algorithms have been implemented:

BFS (Breadth-First Search): An uninformed search algorithm that finds the shortest path in terms of the number of steps.

UCS (Uniform-Cost Search): An uninformed search algorithm that finds the path with the lowest total cost.

A* Search******:** An informed search algorithm that uses an admissible heuristic (Manhattan distance) to efficiently find the optimal, lowest-cost path.

Local Search Replanning: A strategy to handle dynamic, unpredictable obstacles by quickly replanning the route when the current path is blocked.

How to Run and Test the Algorithms
To test the performance of the algorithms on different maps, follow these steps:

Navigate to the /src directory.

Open the desired algorithm file (A_Star.py, BreadthFirstSearch.py, or UniformCostSearch.py).

In the if __name__ == "__main__": block, change the map_filename variable to point to the desired map in the /test_maps directory (e.g., os.path.join('..', 'test_maps', 'large_map.txt')).

Set the start_point and end_point coordinates for your test.

Run the Python file from the command line: python [YourAlgorithmFileName.py]

The program will then output the found path, its total cost, the number of nodes expanded, and the time taken for the search.

Proof-of-Concept for Dynamic Replanning
The dynamic replanning strategy is demonstrated in a separate simulation program.

File Location: /Dynamic Planning Test/dynamic_test.py

Map Used: /test_maps/unpredictable_map.txt

To run the dynamic simulation and generate the required log:

Navigate to the /Dynamic Planning Test directory.

Run the file from the command line: python dynamic_test.py

The console output will serve as the proof-of-concept log, showing the agent's initial plan, its movement, the obstacle's random movement, and the moments when the agent has to replan its route.

Deliverables
Source Code: All Python files are located in the /src and /Dynamic Planning Test directories.

Test Maps: All map files are located in the /test_maps directory.

Report: The project report, containing a detailed analysis and comparison of the algorithms, can be found in report.pdf at the root of this repository.

Demo: A screen recording or screenshots demonstrating the agent's behavior are in the /recordings and /screenshots directories.