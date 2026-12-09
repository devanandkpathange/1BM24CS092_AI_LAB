
import math

board = [" "] * 9

def print_board():
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("--+---+--")


def check_winner():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None


def is_game_over():
    return check_winner() is not None or " " not in board


def score():
    winner = check_winner()

    if winner == "O":
        return 1

    if winner == "X":
        return -1

    return 0


def alpha_beta(alpha, beta, is_maximizing):

    if is_game_over():
        return score()

    if is_maximizing:
        best = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"

                value = alpha_beta(
                    alpha, beta, False
                )

                board[i] = " "

                best = max(best, value)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:
        best = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"

                value = alpha_beta(
                    alpha, beta, True
                )

                board[i] = " "

                best = min(best, value)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


def best_move():
    best_value = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"

            value = alpha_beta(
                -math.inf, math.inf, False
            )

            board[i] = " "

            if value > best_value:
                best_value = value
                move = i

    return move


print("TIC TAC TOE")
print("You are X. Computer is O.")
print("Positions are numbered 1 to 9.")

while not is_game_over():

    print_board()

    try:
        pos = int(input("Enter position (1-9): ")) - 1

        if pos < 0 or pos >= 9 or board[pos] != " ":
            print("Invalid position!")
            continue

        board[pos] = "X"

    except ValueError:
        print("Enter a valid number!")
        continue

    if is_game_over():
        break

    move = best_move()
    board[move] = "O"

    print("Computer chose:", move + 1)


print("\nFINAL BOARD")
print_board()

winner = check_winner()

if winner == "X":
    print("You win!")

elif winner == "O":
    print("Computer wins!")

else:
    print("Draw!")
