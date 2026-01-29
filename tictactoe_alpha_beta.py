import math
empty = " "
ai = "X"
human = "O"
def check_game_winner(board):
    winning_patterns = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8), 
        (0, 4, 8), (2, 4, 6)              
    ]
    for a, b, c in winning_patterns:
        if board[a] == board[b] == board[c] != empty:
            return board[a]
    if empty not in board:
        return "DRAW"
    return None
def minimax(board, depth, is_maximizing , alpha = -math.inf , beta = math.inf):
    result = check_game_winner(board)
    if result == ai:
        return 10 - depth 
    if result == human:
        return depth - 10  
    if result == "DRAW":
        return 0
    if(depth==10): return 0
    if is_maximizing: 
        best_score = -math.inf
        available = [index for index, value in enumerate(board)if value == empty]
        for move in available:
            board[move] = ai
            score = minimax(board, depth + 1, False , alpha , beta)
            alpha = max(alpha , score)
            best_score = max(best_score, score)
            board[move] = empty
            if(alpha>=beta): break
        return best_score
    else: 
        best_score = math.inf
        available = [index for index, value in enumerate(board) if value == empty]
        for move in available:
            board[move] = human
            score = minimax(board, depth + 1, True)
            board[move] = empty
            best_score = min(best_score, score)
            beta = min(beta , score)
            if(alpha>=beta): break
        return best_score
def computer_move(board):
    best_score = -math.inf
    best_move = None
    available = [index for index, value in enumerate(board) if value==empty]
    for move in available:
        board[move] = ai
        score = minimax(board, 0, False)
        board[move] = empty
        if score > best_score:
            best_score = score
            best_move = move
    return best_move
def print_board(board):
    print("Board positions:        Current board:")
    print(" 0 | 1 | 2              {} | {} | {}".format(
        board[0] if board[0] != empty else "0",
        board[1] if board[1] != empty else "1",
        board[2] if board[2] != empty else "2"
    ))
    print("-----------            -----------")
    print(" 3 | 4 | 5              {} | {} | {}".format(
        board[3] if board[3] != empty else "3",
        board[4] if board[4] != empty else "4",
        board[5] if board[5] != empty else "5"
    ))
    print("-----------            -----------")
    print(" 6 | 7 | 8              {} | {} | {}".format(
        board[6] if board[6] != empty else "6",
        board[7] if board[7] != empty else "7",
        board[8] if board[8] != empty else "8"
    ))
def get_human_move(board):
    available = [index for index, value in enumerate(board) if value == empty]
    if not available:
        return None
    print(f"Available positions: {available}")
    while True:
        try:
            move = input("Enter your move (0-8) or 'q' to quit: ").strip()
            if move.lower() == 'q':
                return 'quit'
            move = int(move)
            if move in available:
                return move
            else:
                print(f"Invalid move! Position {move} is not available.")
                print(f"Available positions: {available}")
        except ValueError:
            print("Invalid input! Please enter a number between 0-8 or q' to quit.")
def play_game():
    print("=" * 50)
    print("      TIC-TAC-TOE - MINIMAX AI")
    print("=" * 50)
    print("You are O, AI is X")
    board = [empty] * 9
    game_over = False
    while True:
        first = input("Who should go first? (h)uman or (a)i: ").strip().lower()
        if first in ['h', 'a']:
            break
        print("Please enter 'h' for human or 'a' for AI")
    ai_first = (first == 'a')
    if ai_first:
        print("AI makes the first move...")
        ai_move = computer_move(board)
        board[ai_move] = ai
        print(f"AI chose position {ai_move}")
    while not game_over:
        print_board(board)
        result = check_game_winner(board)
        if result is not None:
            if result == ai:
                print("\nAI WINS!\n")
            elif result == human:
                print("\nYOU WIN!\n")
            else:
                print("\nIT'S A DRAW!\n")
            game_over = True
            break
        print("Your turn (O):")
        move = get_human_move(board)
        if move == 'quit':
            print("Thanks for playing!")
            return 'quit'
        if move is None:
            print("No moves available!")
            break
        board[move] = human
        print(f"You chose position {move}")
        result = check_game_winner(board)
        if result is not None:
            print_board(board)
            if result == ai:
                print("AI WINS!")
            elif result == human:
                print("YOU WIN!")
            else:
                print("IT'S A DRAW!")
            game_over = True
            break
        ai_move = computer_move(board)
        if ai_move is None:
            print(" No moves available!")
            break
        board[ai_move] = ai
        print(f" Done!AI chose position {ai_move}")
    print_board(board)
    return 'continue'
def main():
    while True:
        result = play_game()
        if result == 'quit':
            break
        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break
main()