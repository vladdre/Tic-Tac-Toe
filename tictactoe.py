# Se importa dequeue pentru a folosi cozi pentru mutarile jucatorilor
from collections import deque

# Se initializeaza tabla de joc 3x3 cu spatii goale
board = []
for i in range(3):
    row = []
    for j in range(3):
        row.append(' ')
    board.append(row)

# Se initializeaza cozi pentru a tine evidenta ultimelor 3 mutari ale fiecarui jucator
moves = {}
moves['X'] = deque()
moves['O'] = deque()

# Jucatorul cu 'X' va incepe primul
player = 'X'

# Functie pentru a afisa tabla de joc impreuna cu indicii liniilor si coloanelor
def print_board():
    print("\n    1   2   3")
    print("  -------------")
    i = 1
    for row in board:
        linie = str(i) + " | " + row[0]+ " | " + row[1]+ " | " + row[2] + " |"
        print(linie)
        print("  -------------")
        i = i + 1

# Functie pentru a verifica daca un jucator a castigat
def check_win(p):
    for i in range(3):  
        if board[i][0] == p and board[i][1] == p and board[i][2] == p:  
            return True  
        if board[0][i] == p and board[1][i] == p and board[2][i] == p:  
            return True  
    if board[0][0] == p and board[1][1] == p and board[2][2] == p:  
        return True  
    if board[0][2] == p and board[1][1] == p and board[2][0] == p:  
        return True  
    return False

# Jocul propriu zis
while True:
    # Se afiseaza tabla de joc
    print_board()

    # Daca jucatorul are deja 3 mutari, se anunta care mutare va fi stearsa
    if len(moves[player]) == 3:
        oldx, oldy = moves[player][0]
        print(f"Your oldest move at ({oldx+1} {oldy+1}) will be removed.")

    # Se cere jucatorului sa introduca coordonatele mutarii
    alegere = input(f"Player {player}, enter your move (row column): ")
    coordonate = alegere.split()
    
    # Daca inputul nu are cele 2 coordonate, se cere reintroducerea
    if len(coordonate) != 2:
        print("Invalid input. Please enter row and column.")
        continue

    # Se convertesc coordonatele la int
    x = int(coordonate[0])
    y = int(coordonate[1])
    
    # Se verifica daca coordonatele sunt in intervalul 1-3
    if x < 1 or x > 3 or y < 1 or y > 3:
        print("Coordinates out of range. Please enter values between 1 and 3.")
        continue
    
    # Se verifica daca celula este deja ocupata
    if board[x-1][y-1] != ' ':
        print("Cell already occupied. Choose another cell.")
        continue
    
    # Daca jucatorul are deja 3 mutari, se sterge cea mai veche
    if len(moves[player]) == 3:        
        oldx, oldy = moves[player].popleft()
        board[oldx][oldy] = ' '
    
    # Se plaseaza mutarea pe tabla si se adauga in coada de mutari
    board[x-1][y-1] = player
    moves[player].append((x-1, y-1))
    
    # Se verifica daca jucatorul a castigat
    if check_win(player):
        print_board()
        
        print(f"Player {player} wins!")
        break
    
    # Se schimba jucatorul
    if player == 'X':
        player = 'O'
    else:
        player = 'X'