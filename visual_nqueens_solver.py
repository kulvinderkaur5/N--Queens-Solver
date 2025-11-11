"""
Visual N-Queens Solver
Algorithm: Backtracking
Author: ChatGPT
"""

import tkinter as tk
from tkinter import ttk, messagebox
import time

# =================== CONFIG ===================
CELL_SIZE = 50
COLOR_EMPTY = "#ffffff"
COLOR_QUEEN = "#e74c3c"
COLOR_CURRENT = "#85c1e9"
COLOR_BACKTRACK = "#f1c40f"

# =================== N-QUEENS SOLVER ===================
class NQueensVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Visual N-Queens Solver")
        self.n = tk.IntVar(value=8)
        self.speed = tk.IntVar(value=200)

        self.board = []
        self.cells = []

        self.build_ui()

    # ------------------- UI BUILD -------------------
    def build_ui(self):
        toolbar = tk.Frame(self.root, pady=10)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        tk.Label(toolbar, text="N (Board Size):").pack(side=tk.LEFT)
        tk.Entry(toolbar, textvariable=self.n, width=5).pack(side=tk.LEFT, padx=5)

        tk.Label(toolbar, text="Speed (ms):").pack(side=tk.LEFT, padx=(10,0))
        tk.Entry(toolbar, textvariable=self.speed, width=5).pack(side=tk.LEFT, padx=5)

        tk.Button(toolbar, text="Start", command=self.start_solver).pack(side=tk.LEFT, padx=10)
        tk.Button(toolbar, text="Reset", command=self.reset_board).pack(side=tk.LEFT, padx=5)

        self.canvas_frame = tk.Frame(self.root, pady=10)
        self.canvas_frame.pack()

    # ------------------- BOARD INITIALIZATION -------------------
    def create_board(self):
        self.canvas = tk.Canvas(
            self.canvas_frame, 
            width=self.n.get()*CELL_SIZE, 
            height=self.n.get()*CELL_SIZE, 
            bg=COLOR_EMPTY
        )
        self.canvas.pack()
        self.cells = [[None]*self.n.get() for _ in range(self.n.get())]

        for r in range(self.n.get()):
            for c in range(self.n.get()):
                x1, y1 = c*CELL_SIZE, r*CELL_SIZE
                x2, y2 = x1+CELL_SIZE, y1+CELL_SIZE
                rect = self.canvas.create_rectangle(x1, y1, x2, y2, fill=COLOR_EMPTY, outline="#000")
                self.cells[r][c] = rect

        self.board = [-1]*self.n.get()  # -1 indicates no queen placed

    # ------------------- RESET BOARD -------------------
    def reset_board(self):
        for row in range(self.n.get()):
            for col in range(self.n.get()):
                self.canvas.itemconfig(self.cells[row][col], fill=COLOR_EMPTY)
        self.board = [-1]*self.n.get()

    # ------------------- VALIDITY CHECK -------------------
    def is_safe(self, row, col):
        for r in range(row):
            c = self.board[r]
            if c == col or abs(c-col) == abs(r-row):
                return False
        return True

    # ------------------- BACKTRACKING SOLVER -------------------
    def solve_nqueens(self, row=0):
        if row == self.n.get():
            return True
        for col in range(self.n.get()):
            self.board[row] = col
            self.update_visual(row, col, COLOR_CURRENT)
            self.root.update()
            time.sleep(self.speed.get()/1000)
            if self.is_safe(row, col):
                self.update_visual(row, col, COLOR_QUEEN)
                if self.solve_nqueens(row+1):
                    return True
                # BACKTRACK
                self.update_visual(row, col, COLOR_BACKTRACK)
                self.board[row] = -1
                self.root.update()
                time.sleep(self.speed.get()/1000)
                self.update_visual(row, col, COLOR_EMPTY)
            else:
                self.update_visual(row, col, COLOR_BACKTRACK)
                self.root.update()
                time.sleep(self.speed.get()/1000)
                self.update_visual(row, col, COLOR_EMPTY)
        return False

    # ------------------- VISUAL UPDATE -------------------
    def update_visual(self, row, col, color):
        self.canvas.itemconfig(self.cells[row][col], fill=color)

    # ------------------- START SOLVER -------------------
    def start_solver(self):
        if self.n.get() < 4:
            messagebox.showinfo("Error", "N must be 4 or greater!")
            return
        self.create_board()
        solved = self.solve_nqueens()
        if not solved:
            messagebox.showinfo("Result", "No solution found!")
        else:
            messagebox.showinfo("Result", f"Solution found for N={self.n.get()}!")

# =================== RUN ===================
if __name__ == "__main__":
    root = tk.Tk()
    app = NQueensVisualizer(root)
    root.mainloop()
