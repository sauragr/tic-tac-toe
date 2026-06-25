# Create a Board

def new_board():
    return [[None, None, None], [None, None, None], [None, None, None]]

board = new_board()

# print(board)

# We will take a Board and print it in a more readable format

board = [[None,"2","3"], ["2","2","2"], ["1","2","3"]]

def render(board):

    for i in range(3):
        for j in range(3):
            if board[i][j] == None:
                print(" ", end = " ")
            else:
                print(f"{board[i][j]}", end = " ")
        
        print(" ")


# render(board)

# Get Player Input

def get_move():

    row = int(input("Type your Row here:"))
    column = int(input("Type your Column here:"))

    return [row, column]

# Time to make moves
# Player 1 enters O
# Player 2 enters X

def make_moves(board, moves, player):
    row, column = moves[0], moves[1]

    board[row][column] = player

    return board

# Switch Player 
# Start play with O

def switch_player(player):

    if player == "O":
        player == "X"
    else:
        player = "O"

    return player

# Write function to get winners

def get_winners(board):

    # Check Rows
    for row in board:
        if None not in row and len(set(row)) == 1:
            return row[0]
        
    # Check Columns
    for j in range(3):
        if board[1][j] is not None and board[0][j] == board[1][j] and board[1][j] == board[2][j]:
            return board[0][j]
        
    # Check Diagonals
    if board[1][1] is not None and board[0][0] == board[1][1] and board[1][1] == board[2][2]:
        return board[0][0]
    
    if board[1][1] is not None and board[0][2] == board[1][1] and board[1][1] == board[2][0]:
        return board[0][2]
    
    return False

# print(get_winners(board))

# Check for Draw

def draw(board):
    for row in board:
        if None in row:
            return False
    return True
    

board = new_board()
player = "O"

while True:
    
    render(board)

    moves = get_move()

    make_moves(board, moves, player)

    winner = get_winners(board)
    
    if winner is not False:
        print(f"Winner is {winner}")
        break

    if draw(board):
        print("Sry, the game is a Draw")

    switch_player(player)


