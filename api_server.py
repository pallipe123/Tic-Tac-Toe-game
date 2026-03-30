"""
Flask REST API for Tic Tac Toe Game
Provides backend for online multiplayer, scoring, and leaderboards
Run: flask run
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from ai_minimax import MiniMaxAI
import json
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Store game data (in production: use database)
SCORES_FILE = 'scores.json'
ai = MiniMaxAI()

def load_scores():
    """Load scores from file"""
    if os.path.exists(SCORES_FILE):
        with open(SCORES_FILE, 'r') as f:
            return json.load(f)
    return {"players": [], "games": []}

def save_scores(data):
    """Save scores to file"""
    with open(SCORES_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# ============================================================================
# API ROUTES
# ============================================================================

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok", "message": "Tic Tac Toe API is running"})

@app.route('/api/ai-move', methods=['POST'])
def get_ai_move():
    """
    Get AI move
    POST body: {"board": [list of 9 elements]}
    Returns: {"move": index, "nextBoard": [new board state]}
    """
    try:
        data = request.get_json()
        board = data['board'].copy()
        
        move = ai.best_move(board)
        
        if move != -1:
            board[move] = 'O'
            return jsonify({
                "success": True,
                "move": move,
                "nextBoard": board
            })
        else:
            return jsonify({
                "success": False,
                "message": "No valid moves available"
            })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/api/game/new', methods=['POST'])
def new_game():
    """Start a new game"""
    try:
        data = request.get_json()
        player_name = data.get('playerName', 'Anonymous')
        game_mode = data.get('gameMode', 'ai')
        
        game_id = str(int(datetime.now().timestamp() * 1000))
        
        return jsonify({
            "success": True,
            "gameId": game_id,
            "board": ['', '', '', '', '', '', '', '', ''],
            "currentPlayer": 'X',
            "playerName": player_name,
            "gameMode": game_mode
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/api/game/result', methods=['POST'])
def save_game_result():
    """Save game result to leaderboard"""
    try:
        data = request.get_json()
        scores = load_scores()
        
        game_result = {
            "playerName": data.get('playerName', 'Anonymous'),
            "result": data.get('result'),  # 'win', 'loss', 'draw'
            "timestamp": datetime.now().isoformat(),
            "playerScore": data.get('playerScore', 0),
            "opponentScore": data.get('opponentScore', 0)
        }
        
        scores["games"].append(game_result)
        
        # Update player stats
        player_name = data.get('playerName', 'Anonymous')
        player = next((p for p in scores["players"] if p["name"] == player_name), None)
        
        if player:
            if data.get('result') == 'win':
                player["wins"] += 1
            elif data.get('result') == 'loss':
                player["losses"] += 1
            else:
                player["draws"] += 1
            player["lastPlayed"] = datetime.now().isoformat()
        else:
            scores["players"].append({
                "name": player_name,
                "wins": 1 if data.get('result') == 'win' else 0,
                "losses": 1 if data.get('result') == 'loss' else 0,
                "draws": 1 if data.get('result') == 'draw' else 0,
                "joinedDate": datetime.now().isoformat(),
                "lastPlayed": datetime.now().isoformat()
            })
        
        save_scores(scores)
        
        return jsonify({
            "success": True,
            "message": "Game result saved"
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    """Get top players"""
    try:
        scores = load_scores()
        
        # Sort by wins
        leaderboard = sorted(
            scores["players"],
            key=lambda x: x["wins"],
            reverse=True
        )[:10]
        
        return jsonify({
            "success": True,
            "leaderboard": leaderboard
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/api/player/<name>', methods=['GET'])
def get_player_stats(name):
    """Get specific player statistics"""
    try:
        scores = load_scores()
        player = next((p for p in scores["players"] if p["name"] == name), None)
        
        if player:
            total_games = player["wins"] + player["losses"] + player["draws"]
            win_rate = (player["wins"] / total_games * 100) if total_games > 0 else 0
            
            return jsonify({
                "success": True,
                "player": {
                    **player,
                    "totalGames": total_games,
                    "winRate": round(win_rate, 2)
                }
            })
        else:
            return jsonify({
                "success": False,
                "message": "Player not found"
            }), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/api/validate-move', methods=['POST'])
def validate_move():
    """Validate a move"""
    try:
        data = request.get_json()
        board = data['board']
        position = data['position']
        player = data['player']
        
        if not (0 <= position < 9):
            return jsonify({"valid": False, "message": "Position out of range"})
        
        if board[position] != '':
            return jsonify({"valid": False, "message": "Position already taken"})
        
        # Make move
        board[position] = player
        
        # Check winner
        wins = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        
        winner = None
        for combo in wins:
            if board[combo[0]] == board[combo[1]] == board[combo[2]] and board[combo[0]] != '':
                winner = board[combo[0]]
        
        is_full = '' not in board
        
        return jsonify({
            "valid": True,
            "board": board,
            "winner": winner,
            "draw": is_full and not winner
        })
    except Exception as e:
        return jsonify({"valid": False, "error": str(e)}), 400

@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset all data"""
    try:
        os.remove(SCORES_FILE)
        return jsonify({"success": True, "message": "All data reset"})
    except:
        return jsonify({"success": True, "message": "No data to reset"})

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(e):
    return jsonify({"error": "Internal server error"}), 500

# ============================================================================
# START SERVER
# ============================================================================

if __name__ == '__main__':
    print("Starting Tic Tac Toe API Server...")
    print("API Documentation:")
    print("  GET  /api/health - Check server status")
    print("  POST /api/ai-move - Get AI move")
    print("  POST /api/game/new - Start new game")
    print("  POST /api/game/result - Save game result")
    print("  GET  /api/leaderboard - Get leaderboard")
    print("  GET  /api/player/<name> - Get player stats")
    print("  POST /api/validate-move - Validate move")
    print("\nServer running on http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
