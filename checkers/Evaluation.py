black_man = 1
black_king = 2
red_man = -1
red_king = -2
def evaluate(board):
    score = 0
    for i in range(8):
        for j in range(8):
            piece = board[i][j]
            if piece == 0:
                continue
            elif piece == black_man:
                score += 10
                score += i * 1
            elif piece == black_king:
                score += 18
            elif piece == red_man:
                score -= 10
                score -= (7-i) * 1
            elif piece == red_king:
                score -= 18

            if 2 <= i <= 5 and 2 <= j <= 5:
                if piece > 0:
                    score += 1
                elif piece < 0:
                    score -= 1

            if piece == black_man and i == 0:
                score += 2
            elif piece == red_man and i == 7:
                score -= 2
    return score