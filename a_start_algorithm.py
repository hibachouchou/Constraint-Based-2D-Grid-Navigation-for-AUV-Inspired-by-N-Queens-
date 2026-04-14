import tkinter as tk
from tkinter import messagebox
import math
import heapq
import time
import random

# Algorithme A*
def a_star(grid, start, goal):
    def heuristic(a, b):
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

    rows, cols = len(grid), len(grid[0])
    open_list = []
    heapq.heappush(open_list, (0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1),
                     (-1, -1), (-1, 1), (1, -1), (1, 1)]:
            neighbor = (current[0] + dx, current[1] + dy)
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0:
                if dx != 0 and dy != 0:
                    tentative_g_score = g_score[current] + math.sqrt(2)
                else:
                    tentative_g_score = g_score[current] + 1

                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + heuristic(neighbor, goal)
                    heapq.heappush(open_list, (f_score[neighbor], neighbor))

    return None

# Classe de Visualisation GUI
class AStarVisualizer:
    def __init__(self, master, grid_size=20, cell_size=30):
        self.master = master
        self.grid_size = grid_size
        self.cell_size = cell_size
        self.running = False

        self.grid = [[0 for _ in range(grid_size)] for _ in range(grid_size)]
        self.start = None
        self.goal = None
        self.path = []

        self.init_ui()
        self.reset_game()

    def init_ui(self):
        self.canvas = tk.Canvas(self.master, width=self.grid_size * self.cell_size, height=self.grid_size * self.cell_size)
        self.canvas.pack()

        self.run_button = tk.Button(self.master, text="Lancer A*", command=self.handle_button_click, bg="green", fg="white")
        self.run_button.pack(pady=10)

    def draw_grid(self):
        self.canvas.delete("all")
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                color = "white"
                if self.grid[i][j] == 1:
                    color = "black"
                elif (i, j) == self.start:
                    color = "blue"
                elif (i, j) == self.goal:
                    color = "red"
                elif (i, j) in self.path:
                    color = "green"
                self.canvas.create_rectangle(
                    j * self.cell_size, i * self.cell_size,
                    (j + 1) * self.cell_size, (i + 1) * self.cell_size,
                    fill=color, outline="gray"
                )

    def handle_button_click(self):
        if self.running:
            self.reset_game()
        else:
            self.run_a_star()

    def run_a_star(self):
        self.running = True
        self.path = a_star(self.grid, self.start, self.goal)
        if self.path:
            self.animate_path()
        else:
            messagebox.showerror("Erreur", "Aucun chemin trouvé. Vérifiez les obstacles.")
        self.running = False

    def animate_path(self):
        for step in self.path:
            self.start = step  # Déplacer le robot sur la cellule actuelle
            self.draw_grid()  # Redessiner la grille
            self.master.update()  # Mettre à jour l'interface
            time.sleep(0.1)  # Délai pour l'animation

        # Message de succès une fois le chemin parcouru
        messagebox.showinfo("Félicitations", "Vous avez atteint le drapeau !")
        self.reset_game()

    def reset_game(self):
        self.grid = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        self.path = []

        obstacle_count = int(self.grid_size * self.grid_size * 0.2)
        placed = 0
        while placed < obstacle_count:
            x, y = random.randint(0, self.grid_size - 1), random.randint(0, self.grid_size - 1)
            if self.grid[y][x] == 0:
                self.grid[y][x] = 1
                placed += 1

        while True:
            self.start = (random.randint(0, self.grid_size - 1), random.randint(0, self.grid_size - 1))
            self.goal = (random.randint(0, self.grid_size - 1), random.randint(0, self.grid_size - 1))
            if (self.grid[self.start[0]][self.start[1]] == 0 and
                self.grid[self.goal[0]][self.goal[1]] == 0 and
                self.start != self.goal):
                break

        self.draw_grid()

# Programme Principal
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Visualisation A* : Animation")
    app = AStarVisualizer(root)
    root.mainloop()
