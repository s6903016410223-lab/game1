import tkinter as tk
import random

# ----------------------------
# Window
# ----------------------------
WIDTH = 800
HEIGHT = 600

root = tk.Tk()
root.title("🎯 Click Target Game")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#1e1e2f")
canvas.pack()

score = 0
time_left = 30

# ----------------------------
# Labels
# ----------------------------
score_label = tk.Label(root, text="Score : 0",
                       font=("Segoe UI",16,"bold"),
                       bg="#1e1e2f", fg="white")
score_label.place(x=10,y=10)

time_label = tk.Label(root, text="Time : 30",
                      font=("Segoe UI",16,"bold"),
                      bg="#1e1e2f", fg="white")
time_label.place(x=650,y=10)

target = None

# ----------------------------
# Create Target
# ----------------------------
def new_target():
    global target

    if target:
        canvas.delete(target)

    r = random.randint(25,45)

    x = random.randint(r, WIDTH-r)
    y = random.randint(r+40, HEIGHT-r)

    target = canvas.create_oval(
        x-r,y-r,
        x+r,y+r,
        fill="red",
        outline="white",
        width=3
    )

# ----------------------------
# Click
# ----------------------------
def click(event):
    global score

    items = canvas.find_overlapping(event.x,event.y,event.x,event.y)

    if target in items:
        score += 1
        score_label.config(text=f"Score : {score}")
        new_target()

canvas.bind("<Button-1>",click)

# ----------------------------
# Timer
# ----------------------------
def timer():

    global time_left

    if time_left > 0:
        time_left -= 1
        time_label.config(text=f"Time : {time_left}")
        root.after(1000,timer)
    else:
        canvas.delete("all")
        canvas.create_text(
            WIDTH//2,
            HEIGHT//2,
            text=f"Game Over\nScore = {score}",
            fill="yellow",
            font=("Segoe UI",32,"bold")
        )

new_target()
root.after(1000,timer)

root.mainloop()