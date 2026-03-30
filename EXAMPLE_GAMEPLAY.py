"""
Tic Tac Toe - Example Gameplay Demonstrations
This file shows example outputs and gameplay scenarios.
Use this as a reference for what to expect when running the game.
"""

# ============================================================================
# EXAMPLE 1: CONSOLE VERSION - MAIN MENU
# ============================================================================
"""
PS C:\Users\Dell\Desktop\TTT-game> python main.py


╔═══════════════════════════════╗
║      TIC TAC TOE GAME         ║
║         Python Edition        ║
╚═══════════════════════════════╝


What would you like to do?
1. Play against Computer (AI)
2. Play against Another Player
3. Exit Game
------------------------------
Enter your choice (1/2/3): 1

✅ You selected: Play against Computer
===============================
You are Player X
Computer is Player O
===============================


🎮 Starting new game!


 1 | 2 | 3
-----------
 4 | 5 | 6
-----------
 7 | 8 | 9

"""

# ============================================================================
# EXAMPLE 2: CONSOLE VERSION - FULL GAME SEQUENCE
# ============================================================================
"""
Player X, enter a position (1-9) or 'q' to quit: 5

 1 | 2 | 3
-----------
 4 | X | 6
-----------
 7 | 8 | 9

Computer is thinking...
Computer places O at position 1

 O | 2 | 3
-----------
 4 | X | 6
-----------
 7 | 8 | 9

Player X, enter a position (1-9) or 'q' to quit: 9

 O | 2 | 3
-----------
 4 | X | 6
-----------
 7 | 8 | X

Computer is thinking...
Computer places O at position 3

 O | 2 | O
-----------
 4 | X | 6
-----------
 7 | 8 | X

Player X, enter a position (1-9) or 'q' to quit: 7

 O | 2 | O
-----------
 4 | X | 6
-----------
 X | 8 | X

🏁 GAME OVER! 🏁
X wins!
✅ Player X gets a point!

===============================
SCOREBOARD
Player X (You): 1
Player O (AI):  0
===============================

Do you want to play again? (yes/no): no

What would you like to do?
1. Play against Computer (AI)
2. Play against Another Player
3. Exit Game
------------------------------
Enter your choice (1/2/3): 3

Thanks for playing Tic Tac Toe! 👋
See you next time!
"""

# ============================================================================
# EXAMPLE 3: CONSOLE VERSION - INVALID INPUT HANDLING
# ============================================================================
"""
Player X, enter a position (1-9) or 'q' to quit: abc
❌ Invalid input! Please enter a number between 1 and 9.

Player X, enter a position (1-9) or 'q' to quit: 15
❌ Position must be between 1 and 9!

Player X, enter a position (1-9) or 'q' to quit: 5

 1 | 2 | 3
-----------
 4 | X | 6
-----------
 7 | 8 | 9

Player X, enter a position (1-9) or 'q' to quit: 5
❌ That square is already taken! Choose another.

Player X, enter a position (1-9) or 'q' to quit: 7
"""

# ============================================================================
# EXAMPLE 4: CONSOLE VERSION - COMPUTER AI IN ACTION
# ============================================================================
"""
Scenario: Computer winning

 X | 2 | 3
-----------
 4 | 5 | 6
-----------
 7 | 8 | 9

Computer places O at position 5 (Strategy: Take Center)

 X | 2 | 3
-----------
 4 | O | 6
-----------
 7 | 8 | 9

Player X, enter a position (1-9) or 'q' to quit: 9

 X | 2 | 3
-----------
 4 | O | 6
-----------
 7 | 8 | X

Computer places O at position 1 (Strategy: Block diagonal)
[Computer sees X can win at 5 if... actually 5 is taken]

Computer places O at position 2 (Strategy: Try to win)

 X | O | 3
-----------
 4 | O | 6
-----------
 7 | 8 | X

Player X, enter a position (1-9) or 'q' to quit: 8

 X | O | 3
-----------
 4 | O | 6
-----------
 7 | X | X

Computer is thinking...
Computer places O at position 3

 X | O | O
-----------
 4 | O | 6
-----------
 7 | X | X

🏁 GAME OVER! 🏁
O wins!
✅ Player O gets a point!

===============================
SCOREBOARD
Player X (You): 0
Player O (AI):  1
===============================
"""

# ============================================================================
# EXAMPLE 5: CONSOLE VERSION - DRAW GAME
# ============================================================================
"""
Scenario: Games ends in a draw

 X | O | X
-----------
 O | X | O
-----------
 O | X | X

🏁 GAME OVER! 🏁
Draw!
⚖️  It's a tie!

===============================
SCOREBOARD
Player X (You): 1
Player O (AI):  1
===============================
"""

# ============================================================================
# EXAMPLE 6: GUI VERSION - WINDOW APPEARANCE
# ============================================================================
"""
Main Menu Window (500x600):
┌─────────────────────────────────────┐
│   TIC TAC TOE (centered title)      │
│   Python GUI Game (centered text)   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ Play vs Computer (AI)        │   │
│  │      (Light Blue Button)     │   │
│  └──────────────────────────────┘   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ Play vs Another Player       │   │
│  │      (Light Green Button)    │   │
│  └──────────────────────────────┘   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ Exit Game                    │   │
│  │      (Light Coral Button)    │   │
│  └──────────────────────────────┘   │
│                                     │
│ Choose a game mode to start...     │
└─────────────────────────────────────┘

Actions:
- Click "Play vs Computer" → Game board appears
- Click "Exit Game" → Program closes
"""

# ============================================================================
# EXAMPLE 7: GUI VERSION - GAME BOARD WINDOW
# ============================================================================
"""
Game Board Window (500x600):
┌─────────────────────────────────────┐
│         TIC TAC TOE                 │
│  You (X): 0  |  Computer (O): 0     │
│   Current Player: X                 │
│                                     │
│   ┌─────┬─────┬─────┐              │
│   │     │     │     │              │
│   │  1  │  2  │  3  │              │
│   │     │     │     │              │
│   ├─────┼─────┼─────┤              │
│   │     │  X  │     │              │
│   │  4  │  5  │  6  │ (X in blue)  │
│   │     │     │     │              │
│   ├─────┼─────┼─────┤              │
│   │     │     │     │              │
│   │  7  │  8  │  9  │              │
│   │     │     │     │              │
│   └─────┴─────┴─────┘              │
│                                     │
│  ┌──────────────┐  ┌──────────────┐ │
│  │  New Game    │  │  Main Menu   │ │
│  └──────────────┘  └──────────────┘ │
└─────────────────────────────────────┘

After computer moves:
- Position 1 shows "O" (in red)
- Button is disabled
- Computer responds automatically
- Score stays the same (game in progress)
"""

# ============================================================================
# EXAMPLE 8: GUI VERSION - GAME RESULT POPUP
# ============================================================================
"""
After a complete game, a popup appears:

┌──────────────────────────────┐
│        Game Over             │
├──────────────────────────────┤
│  Player X wins! 🎉           │
│                              │
│  Click 'New Game' to play    │
│  again.                      │
└──────────────────────────────┘
          [OK Button]

Then:
- Score updates on main board
- Board resets
- X and O scores shown updated
"""

# ============================================================================
# EXAMPLE 9: TWO-PLAYER MODE - CONSOLE VERSION
# ============================================================================
"""
What would you like to do?
1. Play against Computer (AI)
2. Play against Another Player
3. Exit Game
------------------------------
Enter your choice (1/2/3): 2

✅ You selected: Two Player Mode
===============================
Player X plays first
Player O plays second
===============================


🎮 Starting new game!


 1 | 2 | 3
-----------
 4 | 5 | 6
-----------
 7 | 8 | 9


Player X, enter a position (1-9) or 'q' to quit: 5

 1 | 2 | 3
-----------
 4 | X | 6
-----------
 7 | 8 | 9


Player O, enter a position (1-9) or 'q' to quit: 1

 O | 2 | 3
-----------
 4 | X | 6
-----------
 7 | 8 | 9

[etc...]
"""

# ============================================================================
# EXAMPLE 10: ERROR HANDLING - TERMINAL INTERRUPT
# ============================================================================
"""
Player X, enter a position (1-9) or 'q' to quit: ^C

Game interrupted. Thanks for playing! 👋

Process ended successfully
"""

# ============================================================================
# EXAMPLE 11: CODE WALKTHROUGH - MAKING A MOVE
# ============================================================================
"""
Step-by-step flow when a player makes a move:

1. display_board() shows current board:
    1 | 2 | 3
   -----------
    4 | 5 | 6
   -----------
    7 | 8 | 9

2. Player sees current state
   Board is represented as 9-element list:
   [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']

3. get_player_move() asks for input:
   "Player X, enter a position (1-9): 5"

4. Input validation:
   - Is it a number? 
   - Is it 1-9?
   - Is square empty?
   - If yes to all → proceed
   - If no → ask again

5. make_move() updates board:
   board[4] = 'X'  # Position 5 = index 4
   [' ', ' ', ' ', ' ', 'X', ' ', ' ', ' ', ' ']

6. display_board() shows updated state:
    1 | 2 | 3
   -----------
    4 | X | 6
   -----------
    7 | 8 | 9

7. game_over() checks for winner
   - Checks all 8 winning combinations
   - Returns None (game continues)
   or
   - Returns 'X' (X wins!)

8. If game continues:
   - current_player switches to 'O'
   - Process repeats for next player
"""

# ============================================================================
# NOTES FOR USERS
# ============================================================================
"""
These examples show typical gameplay scenarios.

Your actual gameplay will vary based on:
1. Your moves in console (different positions)
2. Computer's AI decisions (strategic moves)
3. Game outcomes (win/loss/draw)
4. Button clicks in GUI (order of squares)

Key Takeaways:
- Console version requires keyboard input
- GUI version is simpler (just click)
- AI adapts to your moves
- Scoreboard tracks multiple games
- Both versions use same game logic
- Error handling prevents crashes
- User-friendly messages guide play

Have fun and enjoy the game! 🎮
"""
