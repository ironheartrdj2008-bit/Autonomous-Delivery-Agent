import os
import time
import sys
from collections import deque

def load_grid_from_file(filename):
    grid = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                row = [int(num) for num in line.strip().split()]
                grid.append(row)
        return grid
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def calculate_path_cost(grid, path):
    if not path:
        return 0
    total_cost = 0
    for r, c in path:
        total_cost += grid[r][c]
    return total_cost

def bfs(grid, start, end):
    start_time = time.time()
    if not grid or not grid[0]:
        return None, 0, 0, 0

    rows, cols = len(grid), len(grid[0])
    
    queue = deque([start])
    visited = {start}
    path_details = {start: None}
    nodes_expanded = 1

    while queue:
        current_node = queue.popleft()

        if current_node == end:
            break

        row, col = current_node
        neighbors = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
        
        for neighbor in neighbors:
            n_row, n_col = neighbor

            if 0 <= n_row < rows and 0 <= n_col < cols:
                if grid[n_row][n_col] != 99 and grid[n_row][n_col] != 8 and neighbor not in visited:
                    visited.add(neighbor)
                    path_details[neighbor] = current_node
                    queue.append(neighbor)
                    nodes_expanded += 1
    
    end_time = time.time()
    elapsed_time = end_time - start_time

    if end not in path_details:
        return None, 0, 0, 0

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = path_details.get(current)
    
    path.reverse()
    cost = calculate_path_cost(grid, path)
    return path, cost, nodes_expanded, elapsed_time

if __name__ == "__main__":
    map_filename = os.path.join('test_maps', 'small_map.txt')
    start_point = (0, 0)
    end_point = (6, 6)
    
    loaded_grid = load_grid_from_file(map_filename)
    
    if loaded_grid:
        path, cost, expanded, time_taken = bfs(loaded_grid, start_point, end_point)

        if path:
            print("--- BFS Results ---")
            print("Path found!")
            print("Path:", path)
            print("Total Path Cost:", cost)
            print("Nodes Expanded:", expanded)
            print("Time Taken:", f"{time_taken:.6f}", "seconds")
        else:
            print("No path found.")