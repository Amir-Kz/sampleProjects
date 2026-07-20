import tkinter as tk
import random

# ---------------- SETTINGS ---------------- #

WIDTH = 600
HEIGHT = 600
CELL = 20
SPEED = 100


class SnakeGame:

    def __init__(self, root):
        self.root = root
        self.root.title("🐍 Snake Game")
        self.root.configure(bg="#202020")

        self.score_label = tk.Label(
            root,
            text="Score: 0",
            font=("Arial", 18, "bold"),
            bg="#202020",
            fg="white"
        )
        self.score_label.pack(pady=10)

        self.canvas = tk.Canvas(
            root,
            width=WIDTH,
            height=HEIGHT,
            bg="#111111",
            highlightthickness=2,
            highlightbackground="#00ff88"
        )
        self.canvas.pack()

        self.restart_btn = None
        self.exit_btn = None

        self.root.bind("<Left>", lambda e: self.change_direction("Left"))
        self.root.bind("<Right>", lambda e: self.change_direction("Right"))
        self.root.bind("<Up>", lambda e: self.change_direction("Up"))
        self.root.bind("<Down>", lambda e: self.change_direction("Down"))

        self.reset_game()

    # ---------------- RESET ---------------- #

    def reset_game(self):

        if self.restart_btn:
            self.restart_btn.destroy()

        if self.exit_btn:
            self.exit_btn.destroy()

        self.score = 0
        self.score_label.config(text="Score: 0")

        self.direction = "Right"

        self.snake = [
            (100, 100),
            (80, 100),
            (60, 100)
        ]

        self.running = True

        self.create_food()
        self.draw()
        self.update()

    # ---------------- FOOD ---------------- #

    def create_food(self):

        while True:
            x = random.randint(0, WIDTH // CELL - 1) * CELL
            y = random.randint(0, HEIGHT // CELL - 1) * CELL

            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    # ---------------- DIRECTION ---------------- #

    def change_direction(self, new):

        opposite = {
            "Left": "Right",
            "Right": "Left",
            "Up": "Down",
            "Down": "Up"
        }

        if opposite[self.direction] != new:
            self.direction = new

    # ---------------- UPDATE ---------------- #

    def update(self):

        if not self.running:
            return

        x, y = self.snake[0]

        if self.direction == "Left":
            x -= CELL
        elif self.direction == "Right":
            x += CELL
        elif self.direction == "Up":
            y -= CELL
        elif self.direction == "Down":
            y += CELL

        head = (x, y)

        # Wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            self.game_over()
            return

        # Snake collision
        if head in self.snake:
            self.game_over()
            return

        self.snake.insert(0, head)

        if head == self.food:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.create_food()
        else:
            self.snake.pop()

        self.draw()

        self.root.after(SPEED, self.update)

    # ---------------- DRAW ---------------- #

    def draw(self):

        self.canvas.delete("all")

        # Draw food
        fx, fy = self.food

        self.canvas.create_oval(
            fx + 2,
            fy + 2,
            fx + CELL - 2,
            fy + CELL - 2,
            fill="red",
            outline="darkred",
            width=2
        )

        # Draw snake
        for i, (x, y) in enumerate(self.snake):

            if i == 0:
                color = "#00ff66"     # Head
            else:
                color = "#33cc33"     # Body

            self.canvas.create_rectangle(
                x + 1,
                y + 1,
                x + CELL - 1,
                y + CELL - 1,
                fill=color,
                outline="#006600"
            )

    # ---------------- GAME OVER ---------------- #

    def game_over(self):

        self.running = False

        self.canvas.create_rectangle(
            120,
            220,
            480,
            380,
            fill="#000000",
            outline="white",
            width=2
        )

        self.canvas.create_text(
            WIDTH // 2,
            260,
            text="GAME OVER",
            fill="red",
            font=("Arial", 28, "bold")
        )

        self.canvas.create_text(
            WIDTH // 2,
            310,
            text=f"Final Score: {self.score}",
            fill="white",
            font=("Arial", 18)
        )

        self.restart_btn = tk.Button(
            self.root,
            text="🔄 Restart",
            font=("Arial", 14, "bold"),
            bg="#2196F3",
            fg="white",
            command=self.reset_game
        )

        self.restart_btn.pack(pady=8)

        self.exit_btn = tk.Button(
            self.root,
            text="Exit",
            font=("Arial", 14, "bold"),
            bg="#E53935",
            fg="white",
            command=self.root.destroy
        )

        self.exit_btn.pack()


# ---------------- MAIN ---------------- #

root = tk.Tk()

game = SnakeGame(root)

root.mainloop()