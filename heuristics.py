from config import KNIGHT_DELTAS



def degree(knight, pos):
    return len(knight.legal_moves_from(pos))


def order_moves(knight, moves):
    deg = {}

    for m in moves:
        deg[m]= degree(knight,m)

    if knight.order == 'warnsdorff':
        
        Moves = sorted(moves, key=lambda m: deg[m])
        return Moves

    if knight.order == 'lcv':
        
        Moves = sorted(moves, key=lambda m: deg[m],reverse= True)
        return Moves
    
    
    return moves.copy()
            


def forward_check(knight, move):
    ones = 0
    knight.addMove(move)              

    for x in range(knight.size):
        for y in range(knight.size):
            if (x, y) in knight.visited:
                continue              

            nb = len(knight.legal_moves_from((x, y)))
            dx = x - move[0]
            dy = y - move[1]

            if (abs(dx), abs(dy)) == (1, 2) or (abs(dx), abs(dy)) == (2, 1) :
                nb += 1
            if nb == 1 :
                ones+=1
            else:
                if nb == 0 :
                    knight.removeMove()
                    return False   

    if ones <=1:
        knight.removeMove()   
        return True

    
    knight.removeMove()
    return False


def h4(knight, moves):
    for move in order_moves(knight, moves):
        if knight.consistent(move):
            yield move
