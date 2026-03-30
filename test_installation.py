"""
Tic Tac Toe - Test/Demo Script
This script lets you test both versions of the game and verify everything is working.
Beginners: Run this to make sure your installation is correct.
"""

import sys
import importlib


def test_imports():
    """Test if all required modules can be imported."""
    print("=" * 50)
    print("Testing Imports...")
    print("=" * 50)
    
    modules_to_test = [
        ("tkinter", "GUI Library"),
        ("random", "Random Module"),
    ]
    
    all_good = True
    
    for module_name, description in modules_to_test:
        try:
            importlib.import_module(module_name)
            print(f"[OK] {module_name:15} - {description}")
        except ImportError:
            print(f"[NO] {module_name:15} - {description} (NOT FOUND)")
            if module_name == "tkinter":
                print("   Install with: python -m pip install tk")
            all_good = False
    
    return all_good


def test_game_logic():
    """Test the game_logic module."""
    print("\n" + "=" * 50)
    print("Testing Game Logic...")
    print("=" * 50)
    
    try:
        from game_logic import (
            create_board,
            display_board,
            make_move,
            check_winner,
            PLAYER_X,
            PLAYER_O,
            EMPTY
        )
        
        print("[OK] game_logic.py imported successfully")
        
        # Test board creation
        board = create_board()
        print(f"[OK] Board created: {len(board)} squares")
        
        # Test making moves
        make_move(board, 5, PLAYER_X)
        print("[OK] Move made successfully")
        
        # Test winner check (should be None)
        winner = check_winner(board)
        if winner is None:
            print("[OK] Winner check working (no winner yet)")
        
        # Test board display
        print("\nTest Board Display:")
        print("-" * 30)
        display_board(board)
        print("-" * 30)
        
        return True
        
    except Exception as e:
        print(f"[NO] Error testing game_logic: {e}")
        return False


def test_console_version():
    """Test if console version can be imported."""
    print("\n" + "=" * 50)
    print("Testing Console Version (main.py)...")
    print("=" * 50)
    
    try:
        import main
        print("[OK] main.py imported successfully")
        print("[OK] Console version is ready to run")
        print("   Run with: python main.py")
        return True
    except Exception as e:
        print(f"[NO] Error testing main.py: {e}")
        return False


def test_gui_version():
    """Test if GUI version can be imported."""
    print("\n" + "=" * 50)
    print("Testing GUI Version (gui.py)...")
    print("=" * 50)
    
    try:
        import gui
        print("[OK] gui.py imported successfully")
        print("[OK] GUI version is ready to run")
        print("   Run with: python gui.py")
        return True
    except ImportError as e:
        if "tkinter" in str(e):
            print(f"[WARN] GUI version needs tkinter: {e}")
            print("   Install with: python -m pip install tk")
        else:
            print(f"[NO] Error testing gui.py: {e}")
        return False
    except Exception as e:
        print(f"[NO] Error testing gui.py: {e}")
        return False


def main():
    """Run all tests."""
    print("\n")
    print("=" * 55)
    print("   TIC TAC TOE GAME - Installation Test Script   ")
    print("=" * 55)
    print()
    
    # Run tests
    results = {
        "Imports": test_imports(),
        "Game Logic": test_game_logic(),
        "Console Version": test_console_version(),
        "GUI Version": test_gui_version(),
    }
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    for test_name, result in results.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"{test_name:20} - {status}")
    
    # Overall result
    all_passed = all(results.values())
    console_ready = results["Console Version"]
    
    print("\n" + "=" * 55)
    
    if all_passed:
        print("[YES] ALL TESTS PASSED - Ready to play!")
        print("\nYou can now run:")
        print("  * Console version: python main.py")
        print("  * GUI version:     python gui.py")
    elif console_ready:
        print("[YES] CONSOLE VERSION READY")
        print("\nYou can play the console version:")
        print("  python main.py")
        print("\nNote: GUI version may need tkinter installed")
    else:
        print("[NO] SOME TESTS FAILED")
        print("\nPlease check the errors above and install missing dependencies")
        print("\nFor tkinter install:")
        print("  Windows: python -m pip install tk")
        print("  Linux:   sudo apt-get install python3-tk")
        print("  Mac:     python -m pip install tk (usually included)")
    
    print("\n" + "=" * 55)
    print("For more help, read QUICKSTART.md or README.md")
    print("=" * 55 + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
