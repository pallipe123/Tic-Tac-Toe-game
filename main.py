"""
Tic Tac Toe - Console Version (Main Game)
This is the main console-based game loop for playing Tic Tac Toe.
Beginners: This runs the actual game, handling player turns and game flow.
"""

# Import all the game logic functions from game_logic.py
from game_logic import (
    create_board,
    display_board,
    make_move,
    game_over,
    check_winner,
    get_available_moves,
    computer_move_smart,
    PLAYER_X,
    PLAYER_O,
    EMPTY
)


# ============================================================================
# GAME STATE - Tracking scores and player information
# ============================================================================

class GameState:
    """
    A class to keep track of the game state including scores and settings.
    Beginners: Think of this as a container that remembers important game info.
    """
    
    def __init__(self):
        """Initialize the game state."""
        self.score_x = 0      # Score for Player X
        self.score_o = 0      # Score for Player O
        self.current_board = None  # The current game board
        self.play_vs_computer = False  # Whether playing against AI
        self.current_player = PLAYER_X  # Whose turn is it?
    
    def display_score(self):
        """Show the current score."""
        print("\n" + "=" * 30)
        print("SCOREBOARD")
        print(f"Player X (You): {self.score_x}")
        print(f"Player O (AI):  {self.score_o}")
        print("=" * 30)
    
    def reset_game(self):
        """Start a new game (but keep the score)."""
        self.current_board = create_board()
        self.current_player = PLAYER_X


# ============================================================================
# GAME DISPLAY FUNCTIONS
# ============================================================================

def show_title():
    """Display the game title."""
    print("\n")
    print("╔═══════════════════════════════╗")
    print("║      TIC TAC TOE GAME         ║")
    print("║         Python Edition        ║")
    print("╚═══════════════════════════════╝")
    print("\n")


def show_menu():
    """Display the main menu and get player choice."""
    print("What would you like to do?")
    print("1. Play against Computer (AI)")
    print("2. Play against Another Player")
    print("3. Exit Game")
    print("-" * 30)
    
    choice = input("Enter your choice (1/2/3): ").strip()
    return choice


def show_game_mode_info(play_vs_computer):
    """Show information about the selected game mode."""
    print("\n" + "=" * 30)
    if play_vs_computer:
        print("You are Player X")
        print("Computer is Player O")
    else:
        print("Player X plays first")
        print("Player O plays second")
    print("=" * 30 + "\n")


# ============================================================================
# PLAYER INPUT - Getting moves from players
# ============================================================================

def get_player_move(board, player_name):
    """
    Get a valid move from the player.
    
    Args:
        board (list): The current game board
        player_name (str): Name/symbol of the player
    
    Returns:
        int: Valid position (1-9) for the move
    
    Beginners: This function keeps asking until the player enters a valid move.
    """
    while True:
        # Prompt the player
        prompt = f"\nPlayer {player_name}, enter a position (1-9) or 'q' to quit: "
        user_input = input(prompt).strip()
        
        # Allow quitting
        if user_input.lower() == 'q':
            print("Thanks for playing!")
            exit()
        
        # Try to convert input to integer
        try:
            position = int(user_input)
        except ValueError:
            print("❌ Invalid input! Please enter a number between 1 and 9.")
            continue
        
        # Check if position is valid
        if position < 1 or position > 9:
            print("❌ Position must be between 1 and 9!")
            continue
        
        # Check if square is empty
        if not (1 <= position <= 9) or board[position - 1] != EMPTY:
            print("❌ That square is already taken! Choose another.")
            continue
        
        # Valid move!
        return position


def handle_computer_move(game_state):
    """
    Handle the computer's turn.
    
    Args:
        game_state (GameState): The current game state
    """
    print("\nComputer is thinking...")
    
    # Get the computer's move using smart AI
    move = computer_move_smart(
        game_state.current_board,
        PLAYER_O,
        PLAYER_X
    )
    
    # Display where computer moved
    print(f"Computer places O at position {move}")
    
    # Make the move
    make_move(game_state.current_board, move, PLAYER_O)


# ============================================================================
# MAIN GAME LOOP
# ============================================================================

def play_game(game_state):
    """
    Run a single game.
    
    This function handles the main game loop:
    1. Reset the board
    2. Take turns with players/computer
    3. Check for winner or draw
    4. Update scores
    
    Args:
        game_state (GameState): The game state object
    """
    # Start a fresh game
    game_state.reset_game()
    
    print("\n🎮 Starting new game!\n")
    
    # Main game loop
    while True:
        # Display current board
        display_board(game_state.current_board)
        
        # Check if game is over
        is_over, result = game_over(game_state.current_board)
        
        if is_over:
            # Game is over - display result
            print("🏁 GAME OVER! 🏁")
            print(result)
            
            # Update scoreboard
            if result == "X wins!":
                game_state.score_x += 1
                print("✅ Player X gets a point!")
            elif result == "O wins!":
                game_state.score_o += 1
                print("✅ Player O gets a point!")
            else:
                print("⚖️  It's a tie!")
            
            game_state.display_score()
            break
        
        # Get current player
        if game_state.current_player == PLAYER_X:
            # Player X's turn
            position = get_player_move(game_state.current_board, PLAYER_X)
            make_move(game_state.current_board, position, PLAYER_X)
            game_state.current_player = PLAYER_O
        else:
            # Player O's turn
            if game_state.play_vs_computer:
                # Computer's turn
                handle_computer_move(game_state)
            else:
                # Another player's turn
                position = get_player_move(game_state.current_board, PLAYER_O)
                make_move(game_state.current_board, position, PLAYER_O)
            
            game_state.current_player = PLAYER_X


def ask_play_again():
    """
    Ask the player if they want to play another game.
    
    Returns:
        bool: True if they want to play again, False otherwise
    """
    while True:
        choice = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if choice in ['yes', 'y']:
            return True
        elif choice in ['no', 'n']:
            return False
        else:
            print("Please enter 'yes' or 'no'")


def main():
    """
    Main function - This runs when you execute the program.
    Beginners: Think of this as the "start button" for the game.
    """
    # Show game title
    show_title()
    
    # Create game state
    game_state = GameState()
    
    while True:
        # Show menu and get choice
        choice = show_menu()
        
        if choice == "1":
            # Play against computer
            print("\n✅ You selected: Play against Computer")
            game_state.play_vs_computer = True
            show_game_mode_info(True)
            
            # Play games until player wants to stop
            while True:
                play_game(game_state)
                if not ask_play_again():
                    break
        
        elif choice == "2":
            # Play against another player
            print("\n✅ You selected: Two Player Mode")
            game_state.play_vs_computer = False
            show_game_mode_info(False)
            
            # Play games until players want to stop
            while True:
                play_game(game_state)
                if not ask_play_again():
                    break
        
        elif choice == "3":
            # Exit game
            print("\nThanks for playing Tic Tac Toe! 👋")
            print("See you next time!")
            break
        
        else:
            # Invalid choice
            print("❌ Invalid choice! Please select 1, 2, or 3.\n")


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    This checks if the script is run directly (not imported).
    Beginners: This is standard Python - it means "start here if
    someone runs this file directly"
    """
    try:
        main()
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\nGame interrupted. Thanks for playing! 👋")
    except Exception as e:
        # Handle any unexpected errors
        print(f"\n❌ An error occurred: {e}")
        print("Please try again or contact support.")
