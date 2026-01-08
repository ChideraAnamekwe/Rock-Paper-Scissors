import random
from js import document, console, window

user_wins = 0
computer_wins = 0
options = ["rock", "paper", "scissors"]

def log(message):
    console.log(f"[PYTHON] {message}")

def play(event):
    global user_wins, computer_wins

    # Get which button was clicked
    user_input = event.target.id
    computer_pick = random.choice(options)

    output = document.getElementById("output")
    score = document.getElementById("score")

    log(f"User: {user_input}, Computer: {computer_pick}")

    if user_input == computer_pick:
        result = "🤝 Draw! Play again."
    elif (
        (user_input == "rock" and computer_pick == "scissors") or
        (user_input == "paper" and computer_pick == "rock") or
        (user_input == "scissors" and computer_pick == "paper")
    ):
        user_wins += 1
        result = "🎉 You won!"
    else:
        computer_wins += 1
        result = "❌ You lost!"

    output.innerText = f"Computer picked {computer_pick}. {result}"
    score.innerText = f"You: {user_wins} | Computer: {computer_wins}"

def reset_game(event=None):
    global user_wins, computer_wins

    user_wins = 0
    computer_wins = 0

    document.getElementById("output").innerText = "Game reset. Make your move!"
    document.getElementById("score").innerText = "You: 0 | Computer: 0"

    log("Game reset")

# Expose functions globally for py-click
window.play = play
window.reset_game = reset_game
