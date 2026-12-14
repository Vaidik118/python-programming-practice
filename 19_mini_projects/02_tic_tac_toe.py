# 19_mini_projects/02_tic_tac_toe.py


def display_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_winner(board):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c]:
            return board[a]

    return None


def play_game():
    board = [str(i) for i in range(1, 10)]
    current_player = "X"
    moves = 0

    print("=" * 30)
    print("       TIC-TAC-TOE")
    print("=" * 30)
    print("Player X vs Player O")
    print("Choose a position from 1 to 9.")

    while True:
        display_board(board)

        while True:
            choice = input(
                f"Player {current_player}, choose position (1-9): "
            ).strip()

            if not choice.isdigit() or choice not in "123456789":
                print("Invalid position! Choose a number from 1 to 9.")
                continue

            position = int(choice) - 1

            if board[position] in ("X", "O"):
                print("That position is already occupied!")
                continue

            break

        board[position] = current_player
        moves += 1

        winner = check_winner(board)

        if winner:
            display_board(board)
            print(f"🎉 Player {winner} wins!")
            break

        if moves == 9:
            display_board(board)
            print("It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    play_game()