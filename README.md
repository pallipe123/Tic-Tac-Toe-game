# 🎮 Tic Tac Toe Game - Python Project for Beginners

A complete, beginner-friendly Tic Tac Toe game project with both **console** and **GUI** versions. This project teaches fundamental programming concepts including game logic, user input, data structures, and object-oriented programming.

---

## 📋 Features

✅ **Two Game Modes:**
- Play against AI (Computer with smart strategy)
- Play against another player

✅ **Two Interface Versions:**
- Console-based (text) version
- GUI version with Tkinter (graphical buttons and windows)

✅ **Game Features:**
- 3x3 game board
- Real-time board display
- Win detection (rows, columns, diagonals)
- Draw detection
- Scoreboard tracking
- Restart/New game option
- Clean, beginner-friendly code with detailed comments

✅ **AI Intelligence:**
- Random move mode (basic)
- Smart AI that:
  - Tries to win
  - Blocks player from winning
  - Takes center if available
  - Takes corners strategically
  - Falls back to random move

---

## 📁 Project Structure

```
TTT-game/
│
├── game_logic.py       # Core game functions (no user interface)
├── main.py             # Console version (text-based game)
├── gui.py              # GUI version (graphical interface)
└── README.md           # This file
```

### File Descriptions:

**game_logic.py** (95 lines)
- The "brain" of the game
- Contains all game functions:
  - Board creation and display
  - Move validation
  - Winner detection
  - Tie/draw detection
  - AI moves (random and smart)
- Safe to import and reuse

**main.py** (310 lines)
- Console version of the game
- Handles user input from keyboard
- Manages game flow
- Displays text-based board
- Tracks scores

**gui.py** (350 lines)
- Graphical version using Tkinter
- Creates windows and buttons
- Same game logic as console version
- More visual and user-friendly

---

## 🚀 How to Run

### Prerequisites
- Python 3.6 or higher
- Tkinter (usually comes with Python)

### 1️⃣ Console Version (Easy - No GUI needed)

**Step 1:** Open Command Prompt/PowerShell in the project folder

**Step 2:** Run the game:
```bash
python main.py
```

**Step 3:** Follow the on-screen menu:
- Choose game mode (vs Computer or vs Player)
- Enter positions 1-9 for your moves
- Type 'q' anytime to quit

**Example gameplay:**
```
╔═══════════════════════════════╗
║      TIC TAC TOE GAME         ║
║         Python Edition        ║
╚═══════════════════════════════╝

What would you like to do?
1. Play against Computer (AI)
2. Play against Another Player
3. Exit Game
--------------------------------
Enter your choice (1/2/3): 1

 1 | 2 | 3
-----------
 4 | 5 | 6
-----------
 7 | 8 | 9

Player X, enter a position (1-9): 5
```

---

### 2️⃣ GUI Version (Modern - Graphical Interface)

**Step 1:** Open Command Prompt/PowerShell in the project folder

**Step 2:** Run the game:
```bash
python gui.py
```

**Step 3:** 
- A window will open with buttons
- Click "Play vs Computer" or "Play vs Another Player"
- Click squares to make your moves
- Click "New Game" to restart
- Click "Main Menu" to return to menu

**Features:**
- Click buttons instead of typing numbers
- Colored X's and O's
- Real-time scoreboard
- Responsive interface

---

## 🎯 Game Rules

1. **Board:** 3×3 grid with 9 positions numbered 1-9
2. **Players:** X goes first, O goes second
3. **Win Condition:** Get 3 of your marks in a row (horizontal, vertical, or diagonal)
4. **Draw:** If board fills up with no winner
5. **Positions:**
```
   1 | 2 | 3
   ---------
   4 | 5 | 6
   ---------
   7 | 8 | 9
```

---

## 💻 How to Play Step-by-Step

### Console Version:

```
1. Start the game:
   python main.py

2. See the main menu:
   1. Play against Computer (AI)
   2. Play against Another Player
   3. Exit Game

3. Choose option 1 for AI:
   You become Player X
   Computer becomes Player O
   Computer moves are automatic

4. Enter your move:
   Player X, enter a position (1-9): 5
   (Positions: 1-9 for 3x3 board)

5. Board updates:
    1 | 2 | 3
   -----------
    4 | X | 6         <- Your move at position 5
   -----------
    7 | 8 | 9

6. Computer makes its move (automatic)

7. Continue until:
   - Someone gets 3 in a row (WIN)
   - All 9 squares filled (DRAW)

8. Your score updates:
   SCOREBOARD
   Player X (You): 1
   Player O (AI):  0

9. Play again or exit
```

### GUI Version:

```
1. Start the game:
   python gui.py

2. Window opens with menu
   - Click "Play vs Computer (AI)" button

3. Game board appears with 9 empty squares

4. Current player shown at top

5. Click any empty square to make your move

6. Square fills with your mark

7. Computer automatically makes its move

8. Continue until winner or draw

9. Message box shows result

10. Click "New Game" or "Main Menu"
```

---

## 🧠 Learning Topics (For Beginners)

This project teaches:

1. **Functions** - Organizing code into reusable pieces
   ```python
   def create_board():
       return [" " for _ in range(9)]
   ```

2. **Lists** - Storing data (the game board)
   ```python
   board = [" ", "X", " ", "O", ...]
   ```

3. **Loops** - Repeating actions
   ```python
   for combo in winning_combinations:
       # Check each winning combination
   ```

4. **Conditionals** - Making decisions
   ```python
   if board[0] == board[1] == board[2]:
       # We have a winner!
   ```

5. **Classes** - Organizing related data and functions
   ```python
   class GameState:
       def __init__(self):
           self.score_x = 0
   ```

6. **GUI Programming** - Creating Windows and buttons with Tkinter

7. **Game Logic** - Winner detection, move validation, AI strategy

8. **Comments** - Writing code others can understand

---

## 🤖 AI Strategy Explained

The computer uses this strategy (in order of priority):

1. **Try to Win** - If computer can win next move, do it immediately
2. **Block Player** - If player can win next move, block them
3. **Take Center** - Position 5 is strategically strong
4. **Take Corner** - Positions 1, 3, 7, 9 are next best
5. **Random** - Take any remaining valid move

**Code Example:**
```python
def computer_move_smart(board, computer_player, human_player):
    # Strategy 1: Try to win
    for move in available:
        board_copy = board.copy()
        make_move(board_copy, move, computer_player)
        if check_winner(board_copy) == computer_player:
            return move  # WIN!
    
    # Strategy 2: Block player from winning
    for move in available:
        board_copy = board.copy()
        make_move(board_copy, move, human_player)
        if check_winner(board_copy) == human_player:
            return move  # BLOCK!
    
    # ... etc
```

---

## 🔧 Customization Ideas (For Advanced Learners)

Want to extend the project? Try these:

1. **Better AI** - Implement Minimax algorithm for unbeatable AI
2. **Difficulty Levels** - Easy (random), Medium (smart), Hard (minimax)
3. **Network Play** - Play against opponents online
4. **Sound Effects** - Add beeps on moves, win chimes
5. **Themes** - Different board colors and styles
6. **Mobile Version** - Convert to mobile app with Kivy
7. **Statistics** - Save game history and statistics
8. **Time Limits** - Add timer for each move
9. **Advanced GUI** - Better graphics, animations
10. **Tournament Mode** - Play multiple rounds, track rankings

---

## 📝 Code Examples

### Example 1: Check Winner
```python
def check_winner(board):
    """Check if there's a winner."""
    winning_combinations = [
        [0, 1, 2],  # Top row
        [3, 4, 5],  # Middle row
        [6, 7, 8],  # Bottom row
        [0, 3, 6],  # Left column
        [1, 4, 7],  # Middle column
        [2, 5, 8],  # Right column
        [0, 4, 8],  # Diagonal
        [2, 4, 6],  # Diagonal
    ]
    
    for combo in winning_combinations:
        if (board[combo[0]] != " " and 
            board[combo[0]] == board[combo[1]] == board[combo[2]]):
            return board[combo[0]]  # Return winner
    
    return None  # No winner
```

### Example 2: Make a Move
```python
def make_move(board, position, player):
    """Place a player's mark on the board."""
    index = position - 1  # Convert 1-9 to 0-8
    
    if board[index] != " ":
        return False  # Invalid - already taken
    
    board[index] = player
    return True
```

### Example 3: GUI Button Click Handler
```python
def on_button_click(self, position):
    """Handle when player clicks a board square."""
    board_position = position + 1
    
    if not is_valid_move(self.board, board_position):
        messagebox.showwarning("Invalid", "Square taken!")
        return
    
    make_move(self.board, board_position, self.current_player)
    self.update_button(position, self.current_player)
```

---

## 🐛 Troubleshooting

### Problem: "No module named 'tkinter'"
**Solution:** Install tkinter
```bash
# Windows
python -m pip install tk

# Or on some systems
pip install tkinter
```

### Problem: "ModuleNotFoundError: No module named 'game_logic'"
**Solution:** Make sure you're in the correct directory:
```bash
cd path/to/TTT-game
python main.py
```

### Problem: GUI window doesn't appear
**Solution:** Try running in a different terminal or update Python

### Problem: Can't enter moves in console
**Solution:** Make sure your terminal is active (click the window) before typing

---

## 📊 Project Statistics

- **Total Lines of Code:** ~750 lines
- **Functions:** 20+ functions
- **Comments:** Beginner-friendly explanations throughout
- **Difficulty:** Beginner to Intermediate
- **Learning Time:** 2-4 hours to understand fully

---

## 🎓 Lessons Learned

After completing this project, you'll understand:

✅ How to structure a Python program
✅ How to organize code into functions and classes
✅ How to handle user input and validation
✅ How to implement game logic
✅ How to create a GUI with Tkinter
✅ How to implement basic AI
✅ How to write clean, maintainable code
✅ How to add comments for code clarity

---

## 📚 Further Learning

After this project, explore:

1. **Object-Oriented Programming** - Create Game, Player, Board classes
2. **File I/O** - Save and load game progress
3. **Networking** - Multiplayer over internet
4. **Advanced GUI** - PyQt or PySimpleGUI
5. **Game Development** - Pygame library for better graphics
6. **Algorithms** - Minimax algorithm for perfect AI
7. **Testing** - Unit tests with pytest
8. **Data Structures** - Trees, graphs for AI

---

## 🏆 Project Flow Diagram

```
START
  ↓
MAIN MENU
  ├─→ Option 1: Play vs Computer
  │     ↓
  │   START NEW GAME
  │     ↓
  │   PLAYER X TURN → INPUT MOVE → VALIDATE
  │     ↓
  │   DISPLAY BOARD
  │     ↓
  │   CHECK WINNER/DRAW?
  │     ├─→ YES → SHOW RESULT → UPDATE SCORE
  │     │           ↓
  │     │       PLAY AGAIN?
  │     │       ├→ YES → New Game
  │     │       └→ NO → Main Menu
  │     │
  │     └─→ NO → CONTINUE
  │           ↓
  │         COMPUTER'S TURN
  │           ↓
  │         DO SMART AI MOVE
  │           ↓
  │         DISPLAY BOARD
  │           ↓
  │         CHECK WINNER/DRAW?
  │           ├→ YES → Show Result
  │           └→ NO → Loop back
  │
  ├─→ Option 2: Two Player Mode
  │     (Same as above but alternates players)
  │
  └─→ Option 3: EXIT
        ↓
       END
```

---

## 📞 Support & Questions

If you have questions about any part:

1. **Read the comments** - Each function is explained
2. **Check game_logic.py** - Most game functions are there
3. **Look at examples** - Console version shows how to use functions
4. **Try modifying code** - Test different values to see what happens

---

## 🎉 Congratulations!

You now have a complete, working Tic Tac Toe game! You can:

- ✅ Play against AI
- ✅ Play with friends
- ✅ Understand game programming
- ✅ See both console and GUI approaches
- ✅ Learn from well-commented code

**Next Steps:**
1. Run both versions
2. Play a few games
3. Read through the comments in each file
4. Try modifying the code (change colors, board size, AI difficulty)
5. Share with friends

---

## 📄 License

This project is free to use, modify, and share for learning purposes.

---

**Enjoy the game and happy learning!** 🚀👨‍💻
