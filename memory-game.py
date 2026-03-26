import tkinter as tk
from tkinter import messagebox
import random


class MemoryPuzzleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Puzzle Game")
        self.root.resizable(False, False)

        self.rows = 4
        self.cols = 4
        self.pairs = (self.rows * self.cols) // 2
        self.card_values = []
        self.buttons = []
        self.flipped_cards = []
        self.matched = set()

        self.time_limit = 60
        self.time_left = self.time_limit
        self.game_over = False
        self.locked = False

        self.create_widgets()
        self.start_game()

    def create_widgets(self):
        top_frame = tk.Frame(self.root, padx=10, pady=10)
        top_frame.pack()

        self.timer_label = tk.Label(top_frame, text=f"Time Left: {self.time_left}s", font=("Arial", 14, "bold"))
        self.timer_label.pack(side=tk.LEFT, padx=10)

        self.status_label = tk.Label(top_frame, text="Match all pairs!", font=("Arial", 14))
        self.status_label.pack(side=tk.LEFT, padx=10)

        self.restart_button = tk.Button(top_frame, text="Restart", font=("Arial", 12, "bold"), command=self.start_game)
        self.restart_button.pack(side=tk.RIGHT, padx=10)

        self.board_frame = tk.Frame(self.root, padx=10, pady=10)
        self.board_frame.pack()

    def start_game(self):
        self.time_left = self.time_limit
        self.game_over = False
        self.locked = False
        self.flipped_cards = []
        self.matched = set()
        self.status_label.config(text="Match all pairs!")
        self.timer_label.config(text=f"Time Left: {self.time_left}s")

        for widget in self.board_frame.winfo_children():
            widget.destroy()

        symbols = ["★", "♥", "♦", "♣", "♠", "☀", "☂", "☕"]
        self.card_values = symbols * 2
        random.shuffle(self.card_values)

        self.buttons = []
        index = 0
        for r in range(self.rows):
            row_buttons = []
            for c in range(self.cols):
                btn = tk.Button(
                    self.board_frame,
                    text="?",
                    width=6,
                    height=3,
                    font=("Arial", 16, "bold"),
                    command=lambda i=index: self.flip_card(i)
                )
                btn.grid(row=r, column=c, padx=5, pady=5)
                row_buttons.append(btn)
                index += 1
            self.buttons.append(row_buttons)

        self.root.after(1000, self.update_timer)

    def flip_card(self, index):
        if self.game_over or self.locked:
            return

        row = index // self.cols
        col = index % self.cols

        if index in self.matched:
            return

        if len(self.flipped_cards) == 2:
            return

        btn = self.buttons[row][col]
        if btn["text"] != "?":
            return

        btn.config(text=self.card_values[index], state="disabled")
        self.flipped_cards.append(index)

        if len(self.flipped_cards) == 2:
            self.locked = True
            self.root.after(800, self.check_match)

    def check_match(self):
        first, second = self.flipped_cards
        if self.card_values[first] == self.card_values[second]:
            self.matched.add(first)
            self.matched.add(second)
            self.status_label.config(text="Match found!")
            if len(self.matched) == len(self.card_values):
                self.end_game(win=True)
        else:
            for idx in self.flipped_cards:
                r = idx // self.cols
                c = idx % self.cols
                self.buttons[r][c].config(text="?", state="normal")
            self.status_label.config(text="Try again!")

        self.flipped_cards = []
        self.locked = False

    def update_timer(self):
        if self.game_over:
            return

        self.time_left -= 1
        self.timer_label.config(text=f"Time Left: {self.time_left}s")

        if self.time_left <= 0:
            self.end_game(win=False)
        else:
            self.root.after(1000, self.update_timer)

    def end_game(self, win):
        self.game_over = True
        for row in self.buttons:
            for btn in row:
                btn.config(state="disabled")

        if win:
            self.status_label.config(text="You won!")
            messagebox.showinfo("Memory Puzzle", "Congratulations! You matched all pairs.")
        else:
            self.status_label.config(text="Time's up!")
            messagebox.showwarning("Memory Puzzle", "Time's up! Game over.")

        # Reveal all cards at the end
        for i in range(len(self.card_values)):
            r = i // self.cols
            c = i % self.cols
            self.buttons[r][c].config(text=self.card_values[i])


if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryPuzzleGame(root)
    root.mainloop()