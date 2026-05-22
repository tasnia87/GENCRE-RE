
# import numpy as np
# import matplotlib.pyplot as plt
# import heapq
# import time
#
# # Step 1: Generate *fixed* maze for consistent testing
# def generate_maze(rows, cols, wall_prob=0.3, seed=42):
#     np.random.seed(seed)  # ✅ Fixed random seed for repeatability
#     return np.random.choice([0, 1], size=(rows, cols), p=[1 - wall_prob, wall_prob])
#
#
# # Step 2: Heuristic functions
# def manhattan(a, b):
#     return abs(a[0] - b[0]) + abs(a[1] - b[1])
#
# def euclidean(a, b):
#     return ((a[0] - b[0])**2 + (a[1] - b[1])**2)**0.5
#
# def chebyshev(a, b):
#     return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
#
# def octile(a, b):
#     dx = abs(a[0] - b[0])
#     dy = abs(a[1] - b[1])
#     return (dx + dy) + (2**0.5 - 2) * min(dx, dy)
#
# def weighted_manhattan(a, b, weight=1.2):
#     return weight * (abs(a[0] - b[0]) + abs(a[1] - b[1]))
#
# def zero(a, b):  # For Dijkstra comparison
#     return 0
#
# # Step 3: Choose heuristic interactively
# def select_heuristic():
#     print("\nChoose a heuristic function:")
#     print("1. Manhattan (4-direction)")
#     print("2. Euclidean (8-direction)")
#     print("3. Chebyshev (8-direction, equal cost)")
#     print("4. Octile (8-direction, diagonal √2 cost)")
#     print("5. Weighted Manhattan (faster, less optimal)")
#     print("6. Zero (Dijkstra-style)")
#
#     choice = input("Enter your choice (1-6): ").strip()
#
#     if choice == "1":
#         return manhattan, "Manhattan"
#     elif choice == "2":
#         return euclidean, "Euclidean"
#     elif choice == "3":
#         return chebyshev, "Chebyshev"
#     elif choice == "4":
#         return octile, "Octile"
#     elif choice == "5":
#         return lambda a, b: weighted_manhattan(a, b, 1.2), "Weighted Manhattan"
#     elif choice == "6":
#         return zero, "Zero (Dijkstra)"
#     else:
#         print("Invalid choice, using Manhattan by default.")
#         return manhattan, "Manhattan"
#
# # Step 4: A* Algorithm with traversal tracking and cost
# def astar_with_traversal(maze, start, goal, heuristic):
#     rows, cols = maze.shape
#     open_list = []
#     heapq.heappush(open_list, (heuristic(start, goal), 0, start, [start]))  # (f, g, node, path)
#     visited = set()
#     traversal_order = []
#     cost = 0  # Number of nodes explored
#
#     start_time = time.time()
#
#     while open_list:
#         f, g, (r, c), path = heapq.heappop(open_list)
#         if (r, c) in visited:
#             continue
#         visited.add((r, c))
#         traversal_order.append((r, c))
#         cost += 1
#
#         if (r, c) == goal:
#             end_time = time.time()
#             total_time = end_time - start_time
#             return path, traversal_order, cost, total_time
#
#         # Explore neighbors (4 directions)
#         for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
#             nr, nc = r + dr, c + dc
#             if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0 and (nr, nc) not in visited:
#                 new_g = g + 1
#                 new_f = new_g + heuristic((nr, nc), goal)
#                 heapq.heappush(open_list, (new_f, new_g, (nr, nc), path + [(nr, nc)]))
#
#     end_time = time.time()
#     total_time = end_time - start_time
#     return None, traversal_order, cost, total_time
#
# # Step 5: Visualization (Animated traversal)
# def animate_maze(maze, traversal, path, start, goal):
#     plt.ion()
#     fig, ax = plt.subplots()
#     rows, cols = maze.shape
#
#     def draw_grid():
#         ax.set_xticks(np.arange(-0.5, cols, 1), minor=True)
#         ax.set_yticks(np.arange(-0.5, rows, 1), minor=True)
#         ax.grid(which="minor", color="black", linestyle='-', linewidth=0.8)
#         ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
#
#     for pos in traversal:
#         ax.clear()
#         ax.imshow(maze, cmap='gray', origin='upper')
#         draw_grid()
#         ax.scatter(start[1], start[0], color='green', s=100)
#         ax.scatter(goal[1], goal[0], color='blue', s=100)
#         ax.scatter(pos[1], pos[0], color='yellow', s=60)
#         plt.pause(0.05)
#
#     if path:
#         for pos in path:
#             ax.clear()
#             ax.imshow(maze, cmap='gray', origin='upper')
#             draw_grid()
#             ax.scatter(start[1], start[0], color='green', s=100)
#             ax.scatter(goal[1], goal[0], color='blue', s=100)
#             ax.scatter(*zip(*traversal), color='yellow', s=20, alpha=0.4)
#             ax.scatter(pos[1], pos[0], color='red', s=80)
#             plt.pause(0.1)
#
#     plt.ioff()
#     plt.show()
#
# # Step 6: Main Program
# def main():
#     rows = int(input("Enter number of rows: "))
#     cols = int(input("Enter number of columns: "))
#     wall_prob = float(input("Enter wall probability (0-1, e.g. 0.3): "))
#
#     maze = generate_maze(rows, cols, wall_prob)
#     print("Generated Maze (0 = free, 1 = wall):\n", maze)
#
#     def parse_position(text):
#         return tuple(map(int, text.replace('(', '').replace(')', '').replace(',', ' ').split()))
#
#     while True:
#         start = parse_position(input("Enter start position (row,col): "))
#         goal = parse_position(input("Enter goal position (row,col): "))
#         if maze[start] == 0 and maze[goal] == 0:
#             break
#         else:
#             print("❌ Start or goal is on a wall. Choose open cells (0s).")
#
#     heuristic, h_name = select_heuristic()
#     print(f"\nSelected Heuristic: {h_name}")
#
#     path, traversal, cost, total_time = astar_with_traversal(maze, start, goal, heuristic)
#
#     print("\n--- A* Algorithm Results ---")
#     print(f"✅ Path found: {bool(path)}")
#     print(f"🧭 Nodes explored (cost): {cost}")
#     print(f"⏱ Execution time: {total_time:.6f} seconds")
#
#     if path:
#         animate_maze(maze, traversal, path, start, goal)
#     else:
#         print("❌ No path found.")
#         plt.imshow(maze, cmap='gray', origin='upper')
#         plt.scatter(start[1], start[0], color='green', s=100)
#         plt.scatter(goal[1], goal[0], color='blue', s=100)
#         plt.show()
#
# if __name__ == "__main__":
#     main()
import numpy as np
import matplotlib.pyplot as plt
import heapq
import time
from matplotlib import animation

# Step 1: Generate fixed maze (0 = open, 1 = wall)
def generate_maze(rows, cols, wall_prob=0.3, seed=42):
    np.random.seed(seed)
    return np.random.choice([0, 1], size=(rows, cols), p=[1 - wall_prob, wall_prob])

# Step 2: Heuristic functions
def manhattan(a, b): return abs(a[0] - b[0]) + abs(a[1] - b[1])
def euclidean(a, b): return ((a[0] - b[0])**2 + (a[1] - b[1])**2)**0.5
def chebyshev(a, b): return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
def octile(a, b):
    dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
    return (dx + dy) + (2**0.5 - 2) * min(dx, dy)
def weighted_manhattan(a, b, weight=1.2):
    return weight * (abs(a[0] - b[0]) + abs(a[1] - b[1]))
def zero(a, b): return 0  # Dijkstra

# Step 3: Choose heuristic
def select_heuristic():
    print("\nChoose a heuristic function:")
    print("1. Manhattan (4-direction)")
    print("2. Euclidean (8-direction)")
    print("3. Chebyshev (8-direction, equal cost)")
    print("4. Octile (8-direction, diagonal √2 cost)")
    print("5. Weighted Manhattan (faster, less optimal)")
    print("6. Zero (Dijkstra-style)")

    choice = input("Enter your choice (1-6): ").strip()
    if choice == "1": return manhattan, "Manhattan"
    elif choice == "2": return euclidean, "Euclidean"
    elif choice == "3": return chebyshev, "Chebyshev"
    elif choice == "4": return octile, "Octile"
    elif choice == "5": return lambda a, b: weighted_manhattan(a, b, 1.2), "Weighted Manhattan"
    elif choice == "6": return zero, "Zero (Dijkstra)"
    else:
        print("Invalid choice, using Manhattan by default.")
        return manhattan, "Manhattan"

# Step 4: A* algorithm
def astar_with_traversal(maze, start, goal, heuristic):
    rows, cols = maze.shape
    open_list = []
    heapq.heappush(open_list, (heuristic(start, goal), 0, start, [start]))  # (f, g, node, path)
    visited = set()
    traversal_order = []
    cost = 0

    start_time = time.time()

    while open_list:
        f, g, (r, c), path = heapq.heappop(open_list)
        if (r, c) in visited:
            continue
        visited.add((r, c))
        traversal_order.append((r, c))
        cost += 1

        if (r, c) == goal:
            total_time = time.time() - start_time
            return path, traversal_order, cost, total_time

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:  # 4-direction
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0 and (nr, nc) not in visited:
                new_g = g + 1
                new_f = new_g + heuristic((nr, nc), goal)
                heapq.heappush(open_list, (new_f, new_g, (nr, nc), path + [(nr, nc)]))

    total_time = time.time() - start_time
    return None, traversal_order, cost, total_time

# Step 5: Animate and save as MP4
# def animate_maze(maze, traversal, path, start, goal, filename="astar_path.mp4"):
#     fig, ax = plt.subplots()
#     rows, cols = maze.shape
#
#     def draw_grid():
#         ax.set_xticks(np.arange(-0.5, cols, 1), minor=True)
#         ax.set_yticks(np.arange(-0.5, rows, 1), minor=True)
#         ax.grid(which="minor", color="black", linestyle='-', linewidth=0.8)
#         ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
#
#     frames = []
#     for pos in traversal:
#         frames.append((pos, None))
#     if path:
#         for pos in path:
#             frames.append((None, pos))
#
#     def update(frame):
#         exploring, final = frame
#         ax.clear()
#         ax.imshow(maze, cmap='gray', origin='upper')
#         draw_grid()
#         ax.scatter(start[1], start[0], color='green', s=100)
#         ax.scatter(goal[1], goal[0], color='blue', s=100)
#         ax.scatter(*zip(*traversal[:frames.index(frame)+1]), color='yellow', s=20, alpha=0.4)
#         if exploring:
#             ax.scatter(exploring[1], exploring[0], color='yellow', s=60)
#         if final:
#             ax.scatter(final[1], final[0], color='red', s=80)
#
#     ani = animation.FuncAnimation(fig, update, frames=frames, interval=100, repeat=False)
#     ani.save(filename.replace('.mp4', '.gif'), writer='pillow', fps=10)
#     print(f"🎥 Animation saved as {filename}")
#
#     plt.show()
from matplotlib import animation

from matplotlib import animation
import numpy as np
import matplotlib.pyplot as plt

def animate_maze(maze, traversal, path, start, goal, filename="astar_animation.mp4"):
    """
    Robust animation:
      - maze: 2D array (0=open, 1=wall)
      - traversal: list of (r,c) visited in order
      - path: list of (r,c) from start->goal (may be empty list or None)
    """
    traversal = list(traversal)
    path = list(path) if path else []

    rows, cols = maze.shape
    fig, ax = plt.subplots(figsize=(6,6))

    # Draw base once with reversed gray so 0->white (open), 1->black (wall)
    ax.imshow(maze, cmap='gray_r', origin='upper', vmin=0, vmax=1)
    ax.set_xticks(np.arange(-0.5, cols, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, rows, 1), minor=True)
    ax.grid(which="minor", color="black", linestyle='-', linewidth=0.6)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

    # static start/goal (plotted on top later to ensure visibility)
    start_scatter = ax.scatter(start[1], start[0], s=120, edgecolor='black',
                               linewidth=1.2, zorder=5, marker='o', facecolor='green', label='Start')
    goal_scatter  = ax.scatter(goal[1],  goal[0],  s=120, edgecolor='black',
                               linewidth=1.2, zorder=5, marker='o', facecolor='blue',  label='Goal')

    # dynamic artists (start empty)
    explored_scatter = ax.scatter([], [], s=40, alpha=0.6, zorder=2, marker='o', facecolor='yellow', edgecolor='black', linewidth=0.25, label='Explored')
    current_scatter  = ax.scatter([], [], s=90, alpha=1.0, zorder=6, marker='o', facecolor='yellow', edgecolor='black', linewidth=0.8, label='Current')
    path_scatter     = ax.scatter([], [], s=70, alpha=0.0, zorder=7, marker='o', facecolor='red', edgecolor='black', linewidth=0.8, label='Path')

    ax.legend(loc='upper right', fontsize=8)

    total_frames = max(1, len(traversal) + (len(path) if path else 0))

    # helper to turn empty into correct shape for set_offsets
    def offsets_from_points(points):
        if not points:
            return np.empty((0, 2))
        return np.array([(c, r) for (r, c) in points], dtype=float)

    def update(i):
        # explored up to this frame
        explored_count = min(i + 1, len(traversal))
        explored = traversal[:explored_count]
        explored_scatter.set_offsets(offsets_from_points(explored))

        # current node (only while exploring)
        if i < len(traversal):
            cur = traversal[i]
            current_scatter.set_offsets(np.array([(cur[1], cur[0])], dtype=float))
        else:
            current_scatter.set_offsets(np.empty((0,2)))

        # reveal path after exploration finishes
        if path and i >= len(traversal):
            path_index = i - len(traversal) + 1
            path_index = min(path_index, len(path))
            partial = path[:path_index]
            path_scatter.set_offsets(offsets_from_points(partial))
            alpha = min(1.0, path_index / max(1, len(path)))
            path_scatter.set_alpha(alpha)
        else:
            path_scatter.set_offsets(np.empty((0,2)))
            path_scatter.set_alpha(0.0)

        # ensure start/goal stay on top
        start_scatter.set_offsets(np.array([(start[1], start[0])], dtype=float))
        goal_scatter.set_offsets(np.array([(goal[1], goal[0])], dtype=float))

        return explored_scatter, current_scatter, path_scatter, start_scatter, goal_scatter

    ani = animation.FuncAnimation(fig, update, frames=total_frames, interval=80, blit=False, repeat=False)

    # Try save mp4 only if ffmpeg present; always attempt gif via pillow
    try:
        ani.save(filename, writer='ffmpeg', fps=12)
        print("Saved mp4:", filename)
    except Exception as e:
        print("Could not save mp4 (ffmpeg). Error:", e)

    try:
        gifname = filename.replace('.mp4', '.gif')
        ani.save(gifname, writer='pillow', fps=12)
        print("Saved gif:", gifname)
    except Exception as e:
        print("Could not save gif. Error:", e)

    plt.show()


# Step 6: Main
def main():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    wall_prob = float(input("Enter wall probability (0-1, e.g. 0.3): "))

    maze = generate_maze(rows, cols, wall_prob)
    print("Generated Fixed Maze (0 = free, 1 = wall):\n", maze)

    def parse_position(text):
        return tuple(map(int, text.replace('(', '').replace(')', '').replace(',', ' ').split()))

    while True:
        start = parse_position(input("Enter start position (row,col): "))
        goal = parse_position(input("Enter goal position (row,col): "))
        if maze[start] == 0 and maze[goal] == 0:
            break
        else:
            print("❌ Start or goal is on a wall. Choose open cells (0s).")

    heuristic, name = select_heuristic()
    path, traversal, cost, total_time = astar_with_traversal(maze, start, goal, heuristic)

    print(f"\n--- A* Algorithm using {name} Heuristic ---")
    print(f"✅ Path found: {bool(path)}")
    print(f"🧭 Nodes explored (cost): {cost}")
    print(f"⏱ Execution time: {total_time:.6f} seconds")

    if path:
        animate_maze(maze, traversal, path, start, goal, filename=f"astar_{name}.mp4")
    else:
        print("❌ No path found.")
        plt.imshow(maze, cmap='gray', origin='upper')
        plt.scatter(start[1], start[0], color='green', s=100)
        plt.scatter(goal[1], goal[0], color='blue', s=100)
        plt.show()

if __name__ == "__main__":
    main()
