"""
Tic Tac Toe Game Logic Module
This module contains all the game logic for the Tic Tac Toe game.
Beginners: This file handles how the game works - checking winners, making moves, etc.
"""

import random

# ============================================================================
# GAME CONSTANTS - These are settings for the game
# ============================================================================

# The size of the board (3x3 = 9 squares)
BOARD_SIZE = 3
EMPTY = " "           # Empty square
PLAYER_X = "X"        # Human player
PLAYER_O = "O"        # Computer or second player
COMPUTER = "COMPUTER" # AI player


# ============================================================================
# BOARD INITIALIZATION - Setting up a fresh game board
# ============================================================================

def create_board():
    """
    Create a new empty board for the game.
    
    Returns:
        list: A list of 9 elements representing the 3x3 board.
              Each position can have " " (empty), "X", or "O"
    
    Example:
        board = create_board()
        # Result: [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
    """
    # Create 9 empty spaces: positions 0-8 represent the 3x3 grid
    # Layout:
    # 0 | 1 | 2
    # ---------
    # 3 | 4 | 5
    # ---------
    # 6 | 7 | 8
    return [EMPTY for _ in range(9)]


# ============================================================================
# BOARD DISPLAY - Showing the board to the player
# ============================================================================

def display_board(board):
    """
    Display the board in a nice format for the console.
    
    Args:
        board (list): The current game board
    
    Example output:
         1 | 2 | 3
        -----------
         4 | 5 | 6
        -----------
         7 | 8 | 9
    """
    print("\n")
    # Get each position and replace empty spaces with position numbers
    display_board_values = [
        board[0] if board[0] != EMPTY else "1",
        board[1] if board[1] != EMPTY else "2",
        board[2] if board[2] != EMPTY else "3",
        board[3] if board[3] != EMPTY else "4",
        board[4] if board[4] != EMPTY else "5",
        board[5] if board[5] != EMPTY else "6",
        board[6] if board[6] != EMPTY else "7",
        board[7] if board[7] != EMPTY else "8",
        board[8] if board[8] != EMPTY else "9",
    ]
    
    # Print the board with nice formatting
    print(f" {display_board_values[0]} | {display_board_values[1]} | {display_board_values[2]}")
    print("-----------")
    print(f" {display_board_values[3]} | {display_board_values[4]} | {display_board_values[5]}")
    print("-----------")
    print(f" {display_board_values[6]} | {display_board_values[7]} | {display_board_values[8]}")
    print("\n")


# ============================================================================
# MOVE VALIDATION - Making sure moves are legal
# ============================================================================

def is_valid_move(board, position):
    """
    Check if a move at the given position is valid.
    
    Args:
        board (list): The current game board
        position (int): The position to check (1-9)
    
    Returns:
        bool: True if the move is valid, False otherwise
    
    Validation rules:
        - Position must be between 1 and 9
        - The square must be empty
    """
    # Convert from player input (1-9) to array index (0-8)
    index = position - 1
    
    # Check if position is within valid range
    if index < 0 or index >= 9:
        return False
    
    # Check if the square is empty
    if board[index] != EMPTY:
        return False
    
    return True


def make_move(board, position, player):
    """
    Make a move on the board.
    
    Args:
        board (list): The current game board
        position (int): The position to place the move (1-9)
        player (str): The player making the move ("X" or "O")
    
    Returns:
        bool: True if move was successful, False if invalid
    """
    # Convert from player input (1-9) to array index (0-8)
    index = position - 1
    
    # Check if move is valid
    if not is_valid_move(board, position):
        return False
    
    # Place the player's mark on the board
    board[index] = player
    return True


# ============================================================================
# WINNER DETECTION - Checking if someone won
# ============================================================================

def check_winner(board):
    """
    Check if there's a winner on the board.
    
    Args:
        board (list): The current game board
    
    Returns:
        str: "X" if X wins, "O" if O wins, None if no winner yet
    
    Winning combinations:
        - Any row (horizontal)
        - Any column (vertical)
        - Any diagonal
    """
    # Define all winning combinations (as indices)
    # Rows: [0,1,2], [3,4,5], [6,7,8]
    # Columns: [0,3,6], [1,4,7], [2,5,8]
    # Diagonals: [0,4,8], [2,4,6]
    winning_combinations = [
        # Rows
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        # Columns
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        # Diagonals
        [0, 4, 8],
        [2, 4, 6],
    ]
    
    # Check each winning combination
    for combo in winning_combinations:
        # Get the values at the three positions
        pos1, pos2, pos3 = combo
        
        # If all three positions have the same symbol and are not empty
        if (board[pos1] != EMPTY and 
            board[pos1] == board[pos2] == board[pos3]):
            # We have a winner!
            return board[pos1]
    
    # No winner found
    return None


def is_board_full(board):
    """
    Check if the board is completely filled (draw condition).
    
    Args:
        board (list): The current game board
    
    Returns:
        bool: True if board is full, False otherwise
    """
    # Check if any position is still empty
    for position in board:
        if position == EMPTY:
            return False
    
    # All positions are filled
    return True


def game_over(board):
    """
    Check if the game is over (either someone won or it's a draw).
    
    Args:
        board (list): The current game board
    
    Returns:
        tuple: (is_over, result)
               is_over (bool): True if game is over
               result (str): "X wins", "O wins", "Draw", or None
    """
    # Check for a winner
    winner = check_winner(board)
    if winner:
        return True, f"{winner} wins!"
    
    # Check if board is full (draw)
    if is_board_full(board):
        return True, "Draw!"
    
    # Game is still ongoing
    return False, None


# ============================================================================
# COMPUTER AI - Simple random AI opponent
# ============================================================================

def get_available_moves(board):
    """
    Get a list of all available (empty) positions on the board.
    
    Args:
        board (list): The current game board
    
    Returns:
        list: List of available positions (1-9)
    
    Example:
        board = [' ', 'X', ' ', ' ', 'O', ' ', ' ', ' ', ' ']
        available = get_available_moves(board)
        # Result: [1, 3, 4, 6, 7, 8, 9]
    """
    available = []
    for i in range(9):
        if board[i] == EMPTY:
            # Convert from array index (0-8) to player input (1-9)
            available.append(i + 1)
    return available


def computer_move(board):
    """
    Get the computer's next move (simple random AI).
    
    This is a basic AI that just picks a random empty square.
    Beginners: You could improve this by making the computer smarter
    (e.g., try to win, block opponent's winning move, etc.)
    
    Args:
        board (list): The current game board
    
    Returns:
        int: The position (1-9) where the computer wants to move
    """
    # Get all available moves
    available_moves = get_available_moves(board)
    
    # Pick a random move from available moves
    if available_moves:
        return random.choice(available_moves)
    
    return None


def computer_move_smart(board, computer_player, human_player):
    """
    Get the computer's next move using a simple strategy.
    
    This AI tries to:
    1. Win if possible
    2. Block the player from winning
    3. Take center if available
    4. Take a corner
    5. Take any available space
    
    Args:
        board (list): The current game board
        computer_player (str): "X" or "O"
        human_player (str): The other player "X" or "O"
    
    Returns:
        int: The position (1-9) where the computer wants to move
    """
    available = get_available_moves(board)
    
    # Strategy 1: Try to win
    for move in available:
        # Make a test move
        board_copy = board.copy()
        make_move(board_copy, move, computer_player)
        if check_winner(board_copy) == computer_player:
            return move
    
    # Strategy 2: Block player from winning
    for move in available:
        board_copy = board.copy()
        make_move(board_copy, move, human_player)
        if check_winner(board_copy) == human_player:
            return move
    
    # Strategy 3: Take center if available
    if 5 in available:
        return 5
    
    # Strategy 4: Take a corner
    corners = [1, 3, 7, 9]
    corner_moves = [move for move in available if move in corners]
    if corner_moves:
        return random.choice(corner_moves)
    
    # Strategy 5: Take any available space
    if available:
        return random.choice(available)
    
    return None
