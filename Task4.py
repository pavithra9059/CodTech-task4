import tkinter as tk
import random

# ---------------- Window ----------------
root = tk.Tk()
root.title("🎮 Rock Paper Scissors Game")
root.geometry("600x700")
root.configure(bg="#0B3D0B")  # 💚 GREEN BACKGROUND

# ---------------- Variables ----------------
choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0

# ---------------- Animation Colors ----------------
colors = ["#FFD700", "#00FF7F", "#7CFC00", "#ADFF2F", "#32CD32"]
color_index = 0


def animate_title():
    global color_index
    title.config(fg=colors[color_index])
    color_index = (color_index + 1) % len(colors)
    root.after(400, animate_title)


# ---------------- Game Logic ----------------
def play(user_choice):

    global user_score, computer_score

    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result_text = "🤝 It's a Tie!"

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result_text = "🎉 You Win!"
        user_score += 1

    else:
        result_text = "😢 Computer Wins!"
        computer_score += 1

    result_label.config(
        text=f"You: {user_choice}  |  Computer: {computer_choice}\n{result_text}"
    )

    score_label.config(
        text=f"⭐ Score - You: {user_score}  |  Computer: {computer_score}"
    )


# ---------------- Reset Game ----------------
def reset_game():
    global user_score, computer_score

    user_score = 0
    computer_score = 0

    result_label.config(text="Make your move!")
    score_label.config(text="⭐ Score - You: 0  |  Computer: 0")


# ---------------- Hover Effect ----------------
def hover(btn, enter, leave):
    btn.bind("<Enter>", lambda e: btn.config(bg=enter))
    btn.bind("<Leave>", lambda e: btn.config(bg=leave))


# ---------------- Title ----------------
title = tk.Label(
    root,
    text="🎮 ROCK PAPER SCISSORS 🎮",
    font=("Comic Sans MS", 22, "bold"),
    bg="#0B3D0B",   # 💚 match background
    fg="white"
)

title.pack(pady=25)


# ---------------- Instruction ----------------
info = tk.Label(
    root,
    text="Choose your move 👇",
    font=("Arial", 14),
    bg="#0B3D0B",
    fg="#E0FFE0"
)

info.pack(pady=10)


# ---------------- Buttons ----------------
btn_frame = tk.Frame(root, bg="#0B3D0B")
btn_frame.pack(pady=20)

btn_style = {
    "font": ("Arial", 16, "bold"),
    "fg": "white",
    "width": 10,
    "bd": 0,
    "cursor": "hand2"
}

rock_btn = tk.Button(btn_frame, text="✊ Rock", bg="#2E7D32", command=lambda: play("Rock"), **btn_style)
paper_btn = tk.Button(btn_frame, text="✋ Paper", bg="#388E3C", command=lambda: play("Paper"), **btn_style)
scissors_btn = tk.Button(btn_frame, text="✌ Scissors", bg="#43A047", command=lambda: play("Scissors"), **btn_style)

rock_btn.grid(row=0, column=0, padx=10, pady=10)
paper_btn.grid(row=0, column=1, padx=10, pady=10)
scissors_btn.grid(row=0, column=2, padx=10, pady=10)


# ---------------- Hover Effects ----------------
hover(rock_btn, "#66BB6A", "#2E7D32")
hover(paper_btn, "#81C784", "#388E3C")
hover(scissors_btn, "#A5D6A7", "#43A047")


# ---------------- Result ----------------
result_label = tk.Label(
    root,
    text="Make your move!",
    font=("Arial", 16, "bold"),
    bg="#0B3D0B",
    fg="#FFF176"
)

result_label.pack(pady=30)


# ---------------- Score ----------------
score_label = tk.Label(
    root,
    text="⭐ Score - You: 0  |  Computer: 0",
    font=("Arial", 14),
    bg="#0B3D0B",
    fg="#C8E6C9"
)

score_label.pack(pady=10)


# ---------------- Reset Button ----------------
reset_btn = tk.Button(
    root,
    text="🔄 Reset Game",
    font=("Arial", 14, "bold"),
    bg="#FFD600",
    fg="black",
    command=reset_game,
    bd=0,
    cursor="hand2",
    width=18
)

reset_btn.pack(pady=25)

hover(reset_btn, "#FFEE58", "#FFD600")


# ---------------- Footer ----------------
footer = tk.Label(
    root,
    text="🎯 Play • Win • Enjoy",
    bg="#0B3D0B",
    fg="#A5D6A7",
    font=("Arial", 11)
)

footer.pack(side="bottom", pady=20)


animate_title()
root.mainloop()
