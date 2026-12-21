WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def print_board(x_state, o_state):
    cells = [
        "X" if x_state[i] else ("O" if o_state[i] else str(i))
        for i in range(9)
    ]
    print(f" {cells[0]} | {cells[1]} | {cells[2]} ")
    print("---|---|---")
    print(f" {cells[3]} | {cells[4]} | {cells[5]} ")
    print("---|---|---")
    print(f" {cells[6]} | {cells[7]} | {cells[8]} ")


def check_winner(x_state, o_state):
    for a, b, c in WIN_LINES:
        if x_state[a] and x_state[b] and x_state[c]:
            return "X"
        if o_state[a] and o_state[b] and o_state[c]:
            return "O"
    return None


def main():
    x_state = [0] * 9
    o_state = [0] * 9
    turn = 1  # 1 = X, 0 = O
    print("Welcome to Tic Tac Toe")

    for _ in range(9):
        print_board(x_state, o_state)
        player = "X" if turn == 1 else "O"
        while True:
            try:
                pos = int(input(f"{player}'s turn (0-8): "))
                if 0 <= pos <= 8 and not x_state[pos] and not o_state[pos]:
                    break
                print("Invalid or occupied cell, try again.")
            except ValueError:
                print("Please enter a number between 0 and 8.")

        if turn == 1:
            x_state[pos] = 1
        else:
            o_state[pos] = 1

        winner = check_winner(x_state, o_state)
        if winner:
            print_board(x_state, o_state)
            print(f"{winner} wins!")
            return
        turn = 1 - turn

    print_board(x_state, o_state)
    print("It's a draw!")


if __name__ == "__main__":
    main()
