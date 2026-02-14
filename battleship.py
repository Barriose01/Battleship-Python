#8X8 BATTLESHIP WITH 5 SHIPS EACH
import random as rd
import time
full_squares = []
clean_squares = []
available_squares_pc = []
available_squares_user = []
player_positions = []
pc_positions = []


def welcome():
    while True:
        clear()
        print('''
    _           _   _   _           _     _       
    | |         | | | | | |         | |   (_)      
    | |__   __ _| |_| |_| | ___  ___| |__  _ _ __  
    | '_ \ / _` | __| __| |/ _ \/ __| '_ \| | '_ \ 
    | |_) | (_| | |_| |_| |  __/\__ \ | | | | |_) |
    |_.__/ \__,_|\__|\__|_|\___||___/_| |_|_| .__/ 
                                            | |    
                                            |_|    
            ''')
        print("(1): Start the game")
        print("\n(2): Instructions")
        print("\n(3): Exit")
        option = input().strip()
        if option == "3":
            break
        elif option == "1":
            play()
        elif option == "2":
            instructions()
        else:
            print("\nEnter a valid option")

def play():
    generate_positions_user()

def generate_squares():
    for i in range(1,9):
        
        #CONVERT NUMBERS TO ALPHABETICAL LETTERS IN ORDER 
        letter = chr(ord('A') + i - 1)
        for j in range(1,9):
            full_squares.append(letter + str(j))
            clean_squares.append(letter + str(j))
            available_squares_pc.append(letter + str(j))
            available_squares_user.append(letter + str(j))

#Function to select the positios of the ships
def generate_positions_user():
    ships = 5
    used_positions_user = []
    while ships > 0:
        print("Select a square to put your ship (",ships," ship(s) left)")
        print("Press (q) to exit\n")
        show_own_board()

        position = input().strip().capitalize()
        if position == "Q":
            break
        elif position in used_positions_user:
            print("Position already used. Try a different one\n")
            continue
        elif position not in full_squares:
            print("Position not available. Try a different one\n")
            continue
        else:
            used_positions_user.append(position)
            player_positions.append(position)
        ships -=1
    if ships == 0:
        print("\nYou have selected your 5 positions. Get ready for Battleship!")
        coin_toss()

#Generate the positions of the ships for the opponent
def generate_positions_pc():
    used_positions_pc = []
    i = 0
    while i < 5:
        position = rd.randint(0,len(clean_squares) - 1)
        if position not in used_positions_pc:
            used_positions_pc.append(position)
            pc_positions.append(clean_squares[position])
            i+=1 
        
def combat(first_turn):
    option = 0
    if first_turn:
        option = player_options()
    else:
        pc_select_position()
    while option != "4":
        option = player_options()
        winner = check_scores()
        if winner != "":
            break

def player_options():
    while True:
        print("\n(1): Attack")
        print("\n(2): Show game board")
        print("\n(3): Show own board")
        print("\n(4): Quit")

        option = input().strip()
        if option == "4":
            break
        elif option == "1":
            user_select_position()
            break
        elif option == "2":
            show_board(full_squares)
        elif option == "3":
            show_own_board()
        else:
            print("\nPlease, select a valid option")
    if option != "4":
        if len(pc_positions) > 0:
            pc_select_position()
    return option
        
#Select the position to perform an attack on the opponent
def user_select_position():
    while True:
        print("\nSelect a square to perform an attack")
        print("Press (Q) to go back")
        show_board(available_squares_user)
        select = input().capitalize().strip()
        print("\nYou have selected ",select)
        if select == "Q":
            break
        elif select not in available_squares_user:
            print("\nPlease select a valid option from the board")
        else:
            
            #The selected position gets send as an index
            attack(clean_squares.index(select),"Player",pc_positions)
            break

#Opponent selects a position to perform an attack on the player
def pc_select_position():
    print("\nIt's PC's turn...")
    time.sleep(2)
    while True:
        position = rd.randint(0,len(full_squares) - 1)
        if clean_squares[position] in available_squares_pc:
            break  
    print("Your opponent has chosen: ",available_squares_pc[position])
    attack(position,"PC",player_positions)
    show_board(full_squares)

#Select = index of the selected position
#positions = list of positions from the opposite player
def attack(select,player,positions):
    for index, position in enumerate(positions):
        if clean_squares[select]  == position:
            if player == "Player":
                 print("Great! You just hit one of your opponent's ships")
                 full_squares[select] = "(X)"
                 available_squares_user[select] = "(X)"
                 pc_positions.remove(position)
                 print("Your opponent has",len(pc_positions), "ship(s) left")
            else:
                 print("Oh no! One of your ships have been hit")
                 full_squares[select] = "(*)"
                 available_squares_pc[select] = "(*)"
                 available_squares_user[select] = "(*)"
                 player_positions.remove(position)
                 print("You have",len(player_positions),"ship(s) left")
            break
        if index == len(positions) - 1:
            print("No ship has been hit")

            if full_squares[select] != "(*)" and full_squares[select] != "(X)":
                if player == "Player":
                    available_squares_user[select] = "(-)"
                    full_squares[select] = "(-)"
                else:
                    available_squares_pc[select] = "(-)"
            elif full_squares[select] == "(X)":
                if player == "Player":
                    available_squares_user[select] = "(X)"
                else:
                    available_squares_pc[select] = "(X)"
            elif full_squares[select] == "(*)":
                if player == "Player":
                    available_squares_user[select] = "(*)"
                else:
                    available_squares_pc[select] = "(*)"
            

def show_board(board):
    print()
    for index , square in enumerate(board):
        if (index + 1) % 8 != 0:
            print(square, end= " ")
        else:
            print(square)

def show_own_board():
    own_board = available_squares_user.copy()
    for position in player_positions:
        own_board[clean_squares.index(position)] = "[]"
        
    show_board(own_board)
    
#Coin toss to determine who goes first
def coin_toss():
    while True:
        print("\nLet's flip a coin to determine who starts")
        print("\n(1): Heads")
        print("\n(2): Tails")
        print("\n(3): Quit")
        selection = input().strip()
        if selection == "3":
            break
        elif selection == "1":
            selection = "Heads"
        elif selection == "2":
            selection = "Tails"
        else:
            print("\nPlease enter a valid option")
            continue
        print("The coin has been tossed...")
        time.sleep(1.5)
        coin = rd.randint(1,2)
        if coin == 1:
            coin = "Heads"
        else:
            coin = "Tails"
        print("It landed on ",coin)
        first_turn = False
        if coin == selection:
            print("Great! You win the first turn\n")
            first_turn = True
        else:
            print("Your opponent wins the first turn\n")
        break
    if selection != "3":
        combat(first_turn)
        
def check_scores():
    winner = ""
    if len(pc_positions) == 0 or len (player_positions) == 0:
        if len(pc_positions) == 0:
            print("\nCongratulations! You are the winner of this match!")
            print("Ships left: ")
            print(player_positions)
            winner = "Player"
            
        elif len(player_positions) == 0:
             print("\nWe are sorry, you have lost this match")
             print("Ships left for PC: ")
             print(pc_positions)
             winner = "PC"

    return winner

def clear():
    full_squares.clear()
    player_positions.clear()
    pc_positions.clear()
    available_squares_pc.clear()
    available_squares_user.clear()
    
    generate_squares()
    generate_positions_pc()

def instructions():
    print('''\n
1. Objective

The goal of the game is to sink all 5 of your opponent’s ships before they sink yours.

2. Game Setup

The game is played on an 8×8 grid.

There are two players:

Human player

Computer

Each player has 5 ships.

Each ship occupies exactly one square (no multi-square ships).

Ships are placed secretly on the player’s own board.

3. Boards

Each player interacts with two boards:

Attack Board (Global Board)

Shows all available squares where attacks can be made.

Used to track hits and misses against the opponent.

Defense Board (Your Board)

Shows where your own ships are placed.

4. Symbols & Markings

[ ] → A square that contains a ship (only visible on your own board)

(X) → A successful hit on the opponent’s ship

(*) → A successful hit by the computer on your ship

(-) → An attack that missed (no ship in that square)

5. Turn Order

A coin gets tossed to determine the turns

On your turn:

Choose one square on the opponent’s board to attack.

The square will be marked as:

(X) if you hit a ship

(-) if you miss

On computer's turn:

It randomly attacks one square on your board.

The square will be marked as:

(*) if it hits your ship

(-) if it misses

6. Rules

A square can only be attacked once.

Ships do not move after being placed.

Players cannot see the opponent’s ship locations.

The computer follows the same rules as the player.

7. Winning the Game

The game ends when one player has all 5 of their ships hit.

If you sink all 5 computer ships first → You win! 🎉

If the computer sinks all 5 of your ships first → Computer wins 💻
          ''')
welcome()