"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""
import random
import tkinter as tk
from tkinter import font

def play_round(player_choice: str, computer_choice: str) -> str:
    """
    Determines the result of a rock-paper-scissors round.
    Accepts both player_choice and computer_choice as arguments.
    """
    if player_choice == computer_choice:
        return "It's a tie!"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        return "You win!"
    else:
        return "You lose!"

class RPSGame:
    def __init__(self, master):
        self.master = master
        master.title("Rock Paper Scissors")
        master.geometry("400x320")
        master.configure(bg="#f0f4fc")

        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0

        # Fonts
        self.title_font = font.Font(family="Arial", size=16, weight="bold")
        self.label_font = font.Font(family="Arial", size=12, weight="bold")
        self.result_font = font.Font(family="Arial", size=12)
        self.button_font = font.Font(family="Arial", size=11, weight="bold")

        tk.Label(master, text="Rock Paper Scissors", font=self.title_font, bg="#f0f4fc", fg="#2a3a5c").pack(pady=10)

        tk.Label(master, text="Choose your move:", font=self.label_font, bg="#f0f4fc", fg="#2a3a5c").pack(pady=5)

        self.result_label = tk.Label(master, text="", font=self.result_font, bg="#f0f4fc", fg="#1c7c54")
        self.result_label.pack(pady=10)

        self.computer_label = tk.Label(master, text="", font=self.result_font, bg="#f0f4fc", fg="#2a3a5c")
        self.computer_label.pack(pady=5)

        self.score_label = tk.Label(master, text="Score - You: 0, Computer: 0", font=self.label_font, bg="#f0f4fc", fg="#2a3a5c")
        self.score_label.pack(pady=5)

        self.scoreboard_label = tk.Label(
            master,
            text="Player Wins: 0 | Computer Wins: 0 | Ties: 0",
            font=self.label_font,
            bg="#f0f4fc",
            fg="#2a3a5c"
        )
        self.scoreboard_label.pack(pady=5)

        button_frame = tk.Frame(master, bg="#f0f4fc")
        button_frame.pack(pady=15)

        self.buttons = []
        for choice, color in zip(["rock", "paper", "scissors"], ["#e57373", "#64b5f6", "#81c784"]):
            btn = tk.Button(
                button_frame,
                text=choice.capitalize(),
                width=12,
                font=self.button_font,
                bg=color,
                fg="white",
                activebackground="#fff176",
                activeforeground="#2a3a5c",
                bd=0,
                relief=tk.RAISED,
                cursor="hand2",
                command=lambda c=choice: self.play(c)
            )
            btn.pack(side=tk.LEFT, padx=10)
            self.buttons.append(btn)

        quit_btn = tk.Button(
            master,
            text="Quit",
            font=self.button_font,
            width=10,
            bg="#bdbdbd",
            fg="#2a3a5c",
            activebackground="#ff8a65",
            activeforeground="white",
            bd=0,
            relief=tk.RAISED,
            cursor="hand2",
            command=master.quit
        )
        quit_btn.pack(pady=15)

    def play(self, player_choice):
        options = ["rock", "paper", "scissors"]
        computer_choice = random.choice(options)
        self.computer_label.config(text=f"Computer chose: {computer_choice}")
        result = play_round(player_choice, computer_choice)
        self.result_label.config(text=result)
        if result == "You win!":
            self.player_score += 1
        elif result == "You lose!":
            self.computer_score += 1
        elif result == "It's a tie!":
            self.tie_score += 1
        self.score_label.config(text=f"Score - You: {self.player_score}, Computer: {self.computer_score}")
        self.scoreboard_label.config(
            text=f"Player Wins: {self.player_score} | Computer Wins: {self.computer_score} | Ties: {self.tie_score}"
        )

if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()
