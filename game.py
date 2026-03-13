import tkinter as tk
import random

# Game choices
choices = ["Rock", "Paper", "Scissors"]

# Scores
user_score = 0
computer_score = 0

# Function to play game
def play(user_choice):
    global user_score, computer_score
    computer_choice = random.choice(choices)

    # Decide winner
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
        user_score += 1
    else:
        result = "Computer Wins!"
        computer_score += 1

    result_label.config(
        text=f"You: {user_choice} | Computer: {computer_choice}\n{result}"
    )
    score_label.config(
        text=f"Score - You: {user_score} | Computer: {computer_score}"
    )


# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")

title = tk.Label(root, text="Rock Paper Scissors Game", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Buttons frame
frame = tk.Frame(root)
frame.pack(pady=20)

rock_btn = tk.Button(frame, text="✊", font=("Segoe UI Emoji", 40), width=3, command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(frame, text="✋", font=("Segoe UI Emoji", 40), width=3, command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(frame, text="✌️", font=("Segoe UI Emoji", 40), width=3, command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

# Score label
score_label = tk.Label(root, text="Score - You: 0 | Computer: 0", font=("Arial", 12, "bold"))
score_label.pack(pady=10)

# Run app
root.mainloop()