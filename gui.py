"""
Tic Tac Toe - GUI Version using Tkinter
This is the graphical user interface version of Tic Tac Toe.
Beginners: This uses Tkinter to create buttons and windows instead of console input.
"""

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import random

# Import game logic
from game_logic import (
    create_board,
    make_move,
    game_over,
    check_winner,
    is_valid_move,
    computer_move_smart,
    PLAYER_X,
    PLAYER_O,
    EMPTY
)


# ============================================================================
# GUI APPLICATION CLASS
# ============================================================================

class TicTacToeGUI:
    """
    The main GUI application class for Tic Tac Toe.
    Beginners: This class manages all the windows, buttons, and game logic
    for the graphical interface.
    """
    
    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root: The Tkinter root window
        """
        self.root = root
        self.root.title("Tic Tac Toe Game")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Game state variables
        self.board = None
        self.current_player = PLAYER_X
        self.score_x = 0
        self.score_o = 0
        self.play_vs_computer = False
        self.game_in_progress = True
        
        # Button references (we need these to update them)
        self.buttons = {}
        
        # Create the main menu
        self.create_menu()
    
    def create_menu(self):
        """Create and display the main menu."""
        # Clear any existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Create a title label
        title = tk.Label(
            self.root,
            text="TIC TAC TOE",
            font=("Arial", 32, "bold"),
            fg="darkblue"
        )
        title.pack(pady=20)
        
        # Create subtitle
        subtitle = tk.Label(
            self.root,
            text="Python GUI Game",
            font=("Arial", 14),
            fg="gray"
        )
        subtitle.pack(pady=5)
        
        # Create a frame for buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=30)
        
        # Button: Play vs Computer
        computer_button = tk.Button(
            button_frame,
            text="Play vs Computer (AI)",
            font=("Arial", 14),
            width=25,
            height=2,
            bg="lightblue",
            command=self.start_vs_computer
        )
        computer_button.pack(pady=10)
        
        # Button: Play vs Player
        player_button = tk.Button(
            button_frame,
            text="Play vs Another Player",
            font=("Arial", 14),
            width=25,
            height=2,
            bg="lightgreen",
            command=self.start_vs_player
        )
        player_button.pack(pady=10)
        
        # Button: Exit
        exit_button = tk.Button(
            button_frame,
            text="Exit Game",
            font=("Arial", 14),
            width=25,
            height=2,
            bg="lightcoral",
            command=self.root.quit
        )
        exit_button.pack(pady=10)
        
        # Create info label
        info_label = tk.Label(
            self.root,
            text="Choose a game mode to start playing!",
            font=("Arial", 10),
            fg="gray"
        )
        info_label.pack(pady=20)
    
    def start_vs_computer(self):
        """Start a game against the computer."""
        self.play_vs_computer = True
        self.start_new_game()
    
    def start_vs_player(self):
        """Start a game against another player."""
        self.play_vs_computer = False
        self.start_new_game()
    
    def start_new_game(self):
        """Initialize and display a new game."""
        self.board = create_board()
        self.current_player = PLAYER_X
        self.game_in_progress = True
        self.create_game_gui()
    
    def create_game_gui(self):
        """Create and display the game board GUI."""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Top frame with title and score
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)
        
        title = tk.Label(
            top_frame,
            text="TIC TAC TOE",
            font=("Arial", 20, "bold"),
            fg="darkblue"
        )
        title.pack()
        
        # Score display
        score_text = f"X: {self.score_x}  |  O: {self.score_o}"
        if self.play_vs_computer:
            score_text = f"You (X): {self.score_x}  |  Computer (O): {self.score_o}"
        
        score_label = tk.Label(
            self.root,
            text=score_text,
            font=("Arial", 12),
            fg="darkgreen"
        )
        score_label.pack(pady=5)
        
        # Current player indicator
        player_text = f"Current Player: {self.current_player}"
        self.player_label = tk.Label(
            self.root,
            text=player_text,
            font=("Arial", 11),
            fg="darkred"
        )
        self.player_label.pack(pady=5)
        
        # Create board frame
        board_frame = tk.Frame(self.root)
        board_frame.pack(pady=20)
        
        # Create 3x3 grid of buttons
        self.buttons = {}
        for i in range(9):
            # Calculate row and column
            row = i // 3
            col = i % 3
            
            # Create button
            button = tk.Button(
                board_frame,
                text="",
                font=("Arial", 24, "bold"),
                width=5,
                height=2,
                command=lambda pos=i: self.on_button_click(pos)
            )
            button.grid(row=row, column=col, padx=5, pady=5)
            self.buttons[i] = button
        
        # Bottom frame with buttons
        bottom_frame = tk.Frame(self.root)
        bottom_frame.pack(pady=15)
        
        # Reset button
        reset_button = tk.Button(
            bottom_frame,
            text="New Game",
            font=("Arial", 11),
            width=12,
            bg="lightyellow",
            command=self.start_new_game
        )
        reset_button.pack(side=tk.LEFT, padx=5)
        
        # Menu button
        menu_button = tk.Button(
            bottom_frame,
            text="Main Menu",
            font=("Arial", 11),
            width=12,
            bg="lightgray",
            command=self.create_menu
        )
        menu_button.pack(side=tk.LEFT, padx=5)
        
        # If playing vs computer and it's computer's turn, make a move
        if self.play_vs_computer and self.current_player == PLAYER_O:
            # Schedule computer move after a short delay
            self.root.after(500, self.computer_turn)
    
    def on_button_click(self, position):
        """
        Handle a button click on the game board.
        
        Args:
            position (int): The position (0-8) that was clicked
        """
        # Only allow moves if game is in progress
        if not self.game_in_progress:
            return
        
        # Only allow player moves (not when it's computer's turn)
        if self.play_vs_computer and self.current_player == PLAYER_O:
            messagebox.showwarning("Wait", "It's the computer's turn!")
            return
        
        # Convert position to 1-9 for make_move function
        board_position = position + 1
        
        # Try to make the move
        if not is_valid_move(self.board, board_position):
            messagebox.showwarning("Invalid Move", "That square is already taken!")
            return
        
        # Make the move
        make_move(self.board, board_position, self.current_player)
        
        # Update button display
        self.update_button(position, self.current_player)
        
        # Check if game is over
        is_over, result = game_over(self.board)
        
        if is_over:
            # Game ended
            self.game_in_progress = False
            self.display_game_result(result)
        else:
            # Switch to next player
            self.current_player = PLAYER_O if self.current_player == PLAYER_X else PLAYER_X
            self.update_player_label()
            
            # If playing vs computer and it's now computer's turn
            if self.play_vs_computer and self.current_player == PLAYER_O:
                self.root.after(800, self.computer_turn)
    
    def computer_turn(self):
        """Handle the computer's turn."""
        if not self.game_in_progress:
            return
        
        # Get computer's move
        move = computer_move_smart(self.board, PLAYER_O, PLAYER_X)
        
        if move is None:
            return
        
        # Convert from 1-9 to 0-8 for button index
        position = move - 1
        
        # Make the move
        make_move(self.board, move, PLAYER_O)
        
        # Update button display
        self.update_button(position, PLAYER_O)
        
        # Check if game is over
        is_over, result = game_over(self.board)
        
        if is_over:
            # Game ended
            self.game_in_progress = False
            self.display_game_result(result)
        else:
            # Switch to player's turn
            self.current_player = PLAYER_X
            self.update_player_label()
    
    def update_button(self, position, player):
        """
        Update a button to show the player's move.
        
        Args:
            position (int): The button position (0-8)
            player (str): "X" or "O"
        """
        button = self.buttons[position]
        button.config(text=player)
        
        # Disable the button so it can't be clicked again
        button.config(state=tk.DISABLED)
        
        # Color the button based on player
        if player == PLAYER_X:
            button.config(fg="blue", bg="lightblue")
        else:
            button.config(fg="red", bg="lightcoral")
    
    def update_player_label(self):
        """Update the label showing whose turn it is."""
        self.player_label.config(text=f"Current Player: {self.current_player}")
    
    def display_game_result(self, result):
        """
        Display the game result and update scores.
        
        Args:
            result (str): The game result message
        """
        # Update scores
        if result == "X wins!":
            self.score_x += 1
            message = "Player X wins! 🎉"
        elif result == "O wins!":
            self.score_o += 1
            message = "Player O wins! 🎉"
        else:
            message = "It's a draw! ⚖️"
        
        # Show result
        messagebox.showinfo("Game Over", message + "\n\nClick 'New Game' to play again.")
    
    def run(self):
        """Start the GUI application."""
        self.root.mainloop()


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """Main function to run the GUI application."""
    # Create the root window
    root = tk.Tk()
    
    # Create the application
    app = TicTacToeGUI(root)
    
    # Run the application
    app.run()


if __name__ == "__main__":
    """
    Entry point: This runs when the script is executed directly.
    """
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
