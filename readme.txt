Name: Sarun Shrestha
Date: 11/19/2025
Assignment: Othello
CSC 475 - 001 

Description: 
This program is a command line implementation of the Othello (Reversi) board game.
It supports Human vs. Human and Human vs. AI gameplay with a working Mini-Max algorithm and, Alpha-Beta pruning.

Features: 
1. 8×8 standard Othello board
2. Legal move detection and turn validation
3. Configurable AI using Mini-Max with Alpha-Beta pruning
4. Adjustable search depth but for default it is 3
5. Debug mode that displays the recursive tree with heuristic scores
6. More options using zz, that allows us to complete game using AI vs. AI, turn on the debug mode and alphabeta pruning
7. Final score and winner display

Files:
1. main.py: Entry point for the game. Handles mode selection, main loop, and result display.
2. board.py: Manages board creation, legal move detection, and game state operations.
3. game.py: Controls player turns, input handling, and board updates after each move.
4. logic.py: Contains the Mini-Max algorithm, Alpha-Beta pruning logic, and heuristic evaluation.
5. rowcolumn.py: Handles board printing and coordinate formatting.

How to Run:
Open a terminal in the project directory.
Run: 
        python3 main.py
Choose your play mode and type "zz" to open more options.

To configure AI settings:
1. In the main.java file, we can set two variables as per our needs,
        debug_mode = False
        use_alphabeta = False
    as False if default. But we can change it by making True.
2. To change the difficulty level of the AI. Increasing the depth will make the program slow.
        depth = 3  
    3 is fixed as default but can be changed in the main.java file.

