import os
import heapq
import random
import sys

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

def manhattan_distance(node1, node2):
    r1, c1 = node1
    r2, c2 = node2
    return abs(r1 - r2) + abs(c1 - c2)

def a_star_search(grid, start, end):
    rows, cols = len(grid), len(grid[0])
    
    priority_queue = [(0, 0, start)]
    g_costs = {start: 0}
    path_details = {start: None}

    while priority_queue:
        f_cost, current_g_cost, current_node = heapq.heappop(priority_queue)

        if current_node == end:
            break
        
        row, col = current_node
        neighbors = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
        
        for neighbor in neighbors:
            n_row, n_col = neighbor

            if 0 <= n_row < rows and 0 <= n_col < cols:
                cell_cost = grid[n_row][n_col]
                # Dynamic obstacle is now treated as a blockage during search
                if cell_cost != 99 and cell_cost != 8:
                    new_g_cost = current_g_cost + cell_cost
                    if neighbor not in g_costs or new_g_cost < g_costs[neighbor]:
                        g_costs[neighbor] = new_g_cost
                        h_cost = manhattan_distance(neighbor, end)
                        new_f_cost = new_g_cost + h_cost
                        heapq.heappush(priority_queue, (new_f_cost, new_g_cost, neighbor))
                        path_details[neighbor] = current_node
    
    if end not in path_details:
        return None

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = path_details.get(current)
    
    path.reverse()
    return path

def move_obstacle(grid, obstacle_pos, agent_pos, step_count):
    rows, cols = len(grid), len(grid[0])
    
    # Check if a forced move is needed to demonstrate replanning
    if step_count == 3:  # Force replanning on step 3
        agent_row, agent_col = agent_pos
        # Determine the agent's next move based on a simple heuristic for demonstration
        if agent_row < end_point[0]:
            next_row, next_col = agent_row + 1, agent_col
        elif agent_col < end_point[1]:
            next_row, next_col = agent_row, agent_col + 1
        else:
            # If agent is near the end, just move obstacle randomly
            moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            random.shuffle(moves)
            move = moves[0]
            next_row = obstacle_pos[0] + move[0]
            next_col = obstacle_pos[1] + move[1]

        # Ensure the forced move is within bounds and not an obstacle
        if 0 <= next_row < rows and 0 <= next_col < cols and grid[next_row][next_col] != 99:
            grid[obstacle_pos[0]][obstacle_pos[1]] = 1
            grid[next_row][next_col] = 8
            return (next_row, next_col)
    
    # Default to random movement
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    random.shuffle(moves)
    
    for move in moves:
        new_row = obstacle_pos[0] + move[0]
        new_col = obstacle_pos[1] + move[1]
        
        if 0 <= new_row < rows and 0 <= new_col < cols:
            if grid[new_row][new_col] != 99:
                grid[obstacle_pos[0]][obstacle_pos[1]] = 1
                grid[new_row][new_col] = 8
                return (new_row, new_col)
    
    return obstacle_pos

if __name__ == "__main__":
    map_filename = os.path.join('test_maps', 'unpredictable_map.txt')
    loaded_grid = load_grid_from_file(map_filename)
    
    if loaded_grid:
        start_point = (0, 0)
        end_point = (5, 5)
        current_agent_pos = start_point
        obstacle_pos = (2, 3)
        
        print("\n--- Starting Dynamic Simulation ---")
        
        step_count = 0
        while current_agent_pos != end_point:
            step_count += 1
            print(f"\n--- Step {step_count} ---")
            
            current_path = a_star_search(loaded_grid, current_agent_pos, end_point)
            
            if not current_path or len(current_path) < 2:
                print("No path found. Agent is trapped.")
                break
            
            next_step = current_path[1]
            
            if next_step == obstacle_pos:
                print(f"Agent at {current_agent_pos}. Next step {next_step} is blocked by obstacle! REPLANNING...")
                print(f"Obstacle at {obstacle_pos}.")
                # The agent will re-plan in the next loop iteration.
                # The obstacle will move on the next step, so the agent will find a new path.
            else:
                print(f"Agent moving from {current_agent_pos} to {next_step}.")
                current_agent_pos = next_step
                
                if current_agent_pos != end_point:
                    obstacle_pos = move_obstacle(loaded_grid, obstacle_pos, current_agent_pos, step_count)
                    print(f"Obstacle moved to {obstacle_pos}.")
                else:
                    print("Agent reached destination!")
