import json
from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path(__file__).with_name("history.json")


# Function 1: Welcome Message
def welcome():
    print("=" * 40)
    print("WELCOME TO TIC TAC TOE".center(40))
    print("=" * 40)

    print("\n" + "GAME RULES".center(40))

    print("""
1. This is a two-player game.
2. Player 1 uses X and Player 2 uses O.
3. Select a position between 1 and 9.
4. Three matching symbols in a line win.
5. Occupied positions cannot be selected.
""")
    print("\n" + "LET'S PLAY!".center(40))


# Function 2: Player Registration
def get_player_names():
    # Display Registration Heading
    print("\n" + "PLAYER REGISTRATION".center(40))
    print("=" * 40)
    # Accept and Validate Player 1
    while True:
        player1 = input("\nEnter Player 1 Name: ").strip()
        if player1:
            break
        print("Name cannot be empty.")
    # Accept and Validate Player 2
    while True:
        player2 = input("\nEnter Player 2 Name: ").strip()
        if not player2:
            print("Name cannot be empty.")
        elif player1.lower() == player2.lower():
            print("Both players cannot have the same name.")
        else:
            break
    # Return Both Player Names
    return player1, player2


# Function 3: Assign Player Symbols
def assign_symbols(player1, player2):
    # Create a Dictionary to Assign Symbols
    players = {"X": player1, "O": player2}
    # Display Player Symbols Heading
    print("\n" + "=" * 40)
    print("PLAYER SYMBOLS".center(40))
    print("=" * 40)
    # Display Player 1 Name and Symbol
    print(f"\n{players['X']} : X")
    # Display Player 2 Name and Symbol
    print(f"{players['O']} : O")
    # Return the Dictionary
    return players

# Function 4: Create the Board
def create_board():
    # Create a 3 × 3 board
    board = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]
    # Return the board
    return board


# Function 5: Display the Board
def display_board(board):
    # Display Game Board Heading
    print("\n" + "=" * 40)
    print("GAME BOARD".center(40))
    print("=" * 40)
    print()
    # Traverse each row using enumerate()
    for i, row in enumerate(board):
        # Join and center row elements
        print(" | ".join(row).center(40))
        # Print separator except after the last row
        if i < len(board) - 1:
            print("---+---+---".center(40))


# Function 6: Player's Name their symbol
def get_move(players, current_player):
    # Display Current Player's Name and Symbol
    print(f"\n{players[current_player]}'s Turn ({current_player})")
    while True:
        try:
            # Accept Position and Convert into Integer
            position = int(input("\nEnter position (1-9): "))
            # Check Whether Position is Between 1 and 9
            if 1 <= position <= 9:
                return position
            # Display Error for Invalid Position
            print("Invalid position! Enter a number between 1 and 9.")
        except ValueError:
            # Display Error for Non-Integer Input
            print("Invalid input! Please enter an integer.")


# Function 7: Convert Position into Row and Column
def get_indices(position):
    # Calculate Row Index
    row = (position - 1) // 3
    # Calculate Column Index
    col = (position - 1) % 3
    # Return Both Indices
    return row, col


# Function 8: Position's Occupied
def update_board(board, row, col, current_player):
    # Check whether position is occupied
    if board[row][col] in ("X", "O"):
        print("Position already occupied! Try again.")
        return False
    # Update board with current player's symbol
    board[row][col] = current_player
    return True


# Function 9: Switch Player Turns
def switch_player(current_player):
    if current_player == "X":
        return "O"
    else:
        return "X"
    

# Function 10: Check Winning Conditions
def check_winner(board, current_player):
    # Check Rows and Columns
    for i in range(3):
        # Check Horizontal Rows
        if board[i][0] == board[i][1] == board[i][2] == current_player:
            return True
        # Check Vertical Columns
        if board[0][i] == board[1][i] == board[2][i] == current_player:
            return True
    # Check Main Diagonal
    if board[0][0] == board[1][1] == board[2][2] == current_player:
        return True
    # Check Opposite Diagonal
    if board[0][2] == board[1][1] == board[2][0] == current_player:
        return True
    # No Winner Found
    return False


# Function 11: Play One Round
def play_game(players, starting_player):
    # Initialize Current Player
    current_player = starting_player
    print(f"\n{players[current_player]} will play first!")
    # Initialize Game Board
    board = create_board()
    # Initialize Move Counter
    moves = 0
    # Display Initial Board
    display_board(board)
    # Game Loop
    while True:
        # Get Player Move
        position = get_move(players, current_player)
        # Convert Position into Row and Column
        row, col = get_indices(position)
        # Check and Update Board
        if not update_board(board, row, col, current_player):
            continue
        # Increment Successful Moves
        moves += 1
        # Display Updated Board
        display_board(board)

        # Check Winning Conditions
        if check_winner(board, current_player):
            print("\n" + "=" * 40)
            print("GAME OVER".center(40))
            print("=" * 40)

            print(f"\nCongratulations, {players[current_player]}!")
            print(f"Player {current_player} wins the game!")
            return current_player

        # Check Draw Condition
        if moves == 9:
            print("\n" + "=" * 40)
            print("GAME OVER".center(40))
            print("=" * 40)

            print("\nIt's a Draw!")
            print("Both players played well!")

            return "Draw"

        # Switch Player
        current_player = switch_player(current_player)


# Function 12: Display Scoreboard
def display_scoreboard(players, scoreboard):
    # Calculate Total Rounds
    total_rounds = sum(scoreboard.values())
    # Display Heading
    print("\n" + "=" * 40)
    print("SCOREBOARD".center(40))
    print("=" * 40)
    # Display Scores
    print(f"\nTotal Rounds : {total_rounds}")
    print(f"{players['X']} (X) : {scoreboard['X']}")
    print(f"{players['O']} (O) : {scoreboard['O']}")
    print(f"Draws : {scoreboard['Draw']}")
    print("\n" + "=" * 40)


# Function 13: Replay Option
def play_again():
    while True:
        choice = input(
            "\nPlay again? (Y/N): "
        ).strip().upper()
        if choice in ("Y", "YES"):
            return True
        if choice in ("N", "NO"):
            return False
        print("Please enter Y or N.")


# Function 14: Display Overall Winner
def display_final_result(players, scoreboard):
    print("\n" + "FINAL RESULTS".center(40))
    if scoreboard["X"] > scoreboard["O"]:
        winner = "X"
        print(f"{players['X']} wins the match!")
    elif scoreboard["O"] > scoreboard["X"]:
        winner = "O"
        print(f"{players['O']} wins the match!")
    else:
        winner = "Tie"
        print("The match is a tie!")
    print("Thanks for playing Tic Tac Toe!")
    return winner


# Function 15: Main Function
def main():
    # Welcome Message
    welcome()
    # Get Player Names
    player1, player2 = get_player_names()
    # Assign Player Symbols
    players = assign_symbols(player1, player2) 
    # Initialize Scoreboard
    scoreboard = {
        "X": 0,
        "O": 0,
        "Draw": 0
    }
    # Initialize Starting Player
    starting_player = "X"
    # Multiple Rounds
    while True:
        # Calculate Round Number
        round_number = sum(scoreboard.values()) + 1
        # Display Round Number
        print("\n" + f"ROUND {round_number}".center(40))
        # Play One Round
        result = play_game(players, starting_player)
        # Update Scoreboard
        scoreboard[result] += 1
        # Display Scoreboard
        display_scoreboard(players, scoreboard)
        # Check Replay Option
        if not play_again():
            break
        # Alternate Starting Player
        starting_player = switch_player(starting_player)
    # Display Overall Winner
    winner = display_final_result(players, scoreboard)

    # Save Match History
    try:
        save_match(players, scoreboard, winner)
        print("Match saved to history.json.")

    except (OSError, ValueError) as error:
        print(f"Match not saved. Check history.json: {error}")


# Function 16: Load Previous History
def load_history():
    if not HISTORY_FILE.exists():
        return []
    text = HISTORY_FILE.read_text(encoding="utf-8-sig")
    if not text.strip():
        return []
    history = json.loads(text)
    if not isinstance(history, list):
        raise ValueError("Expected a list of matches.")
    return history

# Function 17: Save match history
def save_match(players, scoreboard, winner):
    # Load Previous History
    history = load_history()
    # Create Match Record
    match = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "player_x": players["X"],
        "player_o": players["O"],
        "x_wins": scoreboard["X"],
        "o_wins": scoreboard["O"],
        "draws": scoreboard["Draw"],
        "winner": winner
    }
    # Add New Match
    history.append(match)
    # Save Updated History
    temp = HISTORY_FILE.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)
    temp.replace(HISTORY_FILE)



# Start Application
if __name__ == "__main__":
    main()


