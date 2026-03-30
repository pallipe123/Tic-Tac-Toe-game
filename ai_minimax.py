"""
Advanced Tic Tac Toe AI - Minimax Algorithm
Unbeatable AI using the Minimax algorithm with alpha-beta pruning
This AI plays perfectly and can never be beaten (only tied)
"""

class MiniMaxAI:
    """
    Minimax AI implementation for unbeatable Tic Tac Toe
    Uses alpha-beta pruning for optimization
    """
    
    def __init__(self):
        self.human = 'X'
        self.ai = 'O'
        self.empty = ''
        self.wins = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
    
    def evaluate(self, board):
        """
        Evaluate the board state
        +10 if AI wins, -10 if human wins, 0 if draw
        """
        for win in self.wins:
            if board[win[0]] == board[win[1]] == board[win[2]]:
                if board[win[0]] == self.ai:
                    return 10
                elif board[win[0]] == self.human:
                    return -10
        return 0
    
    def is_terminal(self, board):
        """Check if game is over"""
        return self.evaluate(board) != 0 or '' not in board
    
    def minimax(self, board, depth, is_maximizing, alpha=-float('inf'), beta=float('inf')):
        """
        Minimax algorithm with alpha-beta pruning
        Returns the best score for the current position
        """
        score = self.evaluate(board)
        
        # Terminal states
        if score == 10:
            return score - depth
        if score == -10:
            return score + depth
        if '' not in board:
            return 0
        
        if is_maximizing:
            max_eval = -float('inf')
            for i in range(9):
                if board[i] == '':
                    board[i] = self.ai
                    eval = self.minimax(board, depth + 1, False, alpha, beta)
                    board[i] = ''
                    max_eval = max(max_eval, eval)
                    alpha = max(alpha, eval)
                    if beta <= alpha:
                        break
            return max_eval
        else:
            min_eval = float('inf')
            for i in range(9):
                if board[i] == '':
                    board[i] = self.human
                    eval = self.minimax(board, depth + 1, True, alpha, beta)
                    board[i] = ''
                    min_eval = min(min_eval, eval)
                    beta = min(beta, eval)
                    if beta <= alpha:
                        break
            return min_eval
    
    def best_move(self, board):
        """Find the best move for AI"""
        best_score = -float('inf')
        best_index = -1
        
        for i in range(9):
            if board[i] == '':
                board[i] = self.ai
                score = self.minimax(board, 0, False)
                board[i] = ''
                
                if score > best_score:
                    best_score = score
                    best_index = i
        
        return best_index

# Test
if __name__ == "__main__":
    ai = MiniMaxAI()
    test_board = ['X', '', '', '', '', '', '', '', '']
    move = ai.best_move(test_board.copy())
    print(f"AI Best Move: Position {move} (Center)")
