import tkinter as tk

def click(value):
    """Add the clicked button to the display."""
    entry.insert(tk.END, value)


def clear():
    """Clear the display."""
    entry.delete(0, tk.END)


def calculate():
    """Evaluate the expression."""
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


# ---------------- Main Window ---------------- #

root = tk.Tk()
root.title("Calculator")
root.geometry("400x500")
root.minsize(350, 450)
root.configure(bg="light gray")

# ---------------- Display ---------------- #

entry = tk.Entry(
    root,
    font=("Arial", 22),
    justify="right",
    bd=8
)
entry.pack(fill="x", padx=10, pady=10, ipady=10)

# ---------------- Buttons ---------------- #

frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=10, pady=10)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

# Configure grid to expand evenly
for row in range(4):
    frame.grid_rowconfigure(row, weight=1)

for col in range(4):
    frame.grid_columnconfigure(col, weight=1)

# Create buttons
for r in range(4):
    for c in range(4):
        text = buttons[r][c]

        if text == "=":
            cmd = calculate
        elif text == "C":
            cmd = clear
        else:
            cmd = lambda t=text: click(t)

        button = tk.Button(
            frame,
            text=text,
            font=("Arial", 18, "bold"),
            command=cmd
        )

        button.grid(
            row=r,
            column=c,
            sticky="nsew",
            padx=5,
            pady=5
        )
if __name__ == "__main__":
    root.mainloop()