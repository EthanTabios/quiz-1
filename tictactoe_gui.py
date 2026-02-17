import tkinter as tk

root = tk.Tk()
root.title("Tic Tac Toe")

current_player = "X"
board = [""] * 9


def check_winner():
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]
    if "" not in board:
        return "Tie"
    return None


def button_click(i):
    global current_player

    if board[i] == "":
        board[i] = current_player
        buttons[i]["text"] = current_player

        result = check_winner()
        if result:
            status["text"] = f"Winner: {result}" if result != "Tie" else "It's a Tie!"
            for btn in buttons:
                btn["state"] = "disabled"
            return

        current_player = "O" if current_player == "X" else "X"
        status["text"] = f"Player {current_player}'s turn"


def reset_game():
    global current_player, board
    current_player = "X"
    board = [""] * 9
    status["text"] = "Player X's turn"
    for btn in buttons:
        btn["text"] = ""
        btn["state"] = "normal"


buttons = []
for i in range(9):
    btn = tk.Button(root, text="", font=("Monaco", 24), width=5, height=2,
                    command=lambda i=i: button_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

status = tk.Label(root, text="Player X's turn", font=("Monaco", 14))
status.grid(row=3, column=0, columnspan=3)

reset_btn = tk.Button(root, text="Restart", command=reset_game)
reset_btn.grid(row=4, column=0, columnspan=3)

root.mainloop()
