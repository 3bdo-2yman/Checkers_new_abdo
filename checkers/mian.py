import pygame
from checkers.constant import WIDTH, HEIGHT, SQUARE_SIZE, RED, BLACK, WHITE, BLUE, GREY
from checkers.Rule2 import Board
from checkers.Rule1 import RED as RED_PLAYER, BLACK as BLACK_PLAYER, opponent

pygame.init()

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Checkers")
FPS = 60

# لون مميز للقطع الحمراء حتى لا تختفي فوق مربعات الرقعة الحمراء
PIECE_RED = (200, 30, 30)
CROWN_COLOR = (255, 215, 0)  # لون ذهبي لتمييز الملك (King)


def get_row_col_from_mouse(pos):
    x, y = pos
    row = y // SQUARE_SIZE
    col = x // SQUARE_SIZE
    return row, col


def draw_game(win, board, valid_moves, selected_pos):
    # 1. رسم مربعات الرقعة
    win.fill(BLACK)
    for row in range(8):
        for col in range(row % 2, 8, 2):
            pygame.draw.rect(
                win,
                RED,
                (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE),
            )

    # 2. رسم إطار أزرق حول القطعة المختارة حالياً
    if selected_pos is not None:
        sr, sc = selected_pos
        pygame.draw.rect(
            win,
            BLUE,
            (sc * SQUARE_SIZE, sr * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE),
            4,
        )

    # 3. رسم القطع من board.grid (الخاص بـ Rule1 & Rule2)
    for row in range(8):
        for col in range(8):
            piece = board.get(row, col)
            if piece is not None:
                x = SQUARE_SIZE * col + SQUARE_SIZE // 2
                y = SQUARE_SIZE * row + SQUARE_SIZE // 2
                radius = SQUARE_SIZE // 2 - 12

                color = PIECE_RED if piece.color == RED_PLAYER else WHITE
                pygame.draw.circle(win, GREY, (x, y), radius + 3)
                pygame.draw.circle(win, color, (x, y), radius)

                # رسم دائرة ذهبية في المنتصف إذا أصبحت القطعة ملكاً (King)
                if piece.king:
                    pygame.draw.circle(win, CROWN_COLOR, (x, y), radius // 2)

    # 4. رسم دوائر زرقاء توضح الأماكن المتاحة للحركة
    for move in valid_moves:
        er, ec = move.end
        x = SQUARE_SIZE * ec + SQUARE_SIZE // 2
        y = SQUARE_SIZE * er + SQUARE_SIZE // 2
        pygame.draw.circle(win, BLUE, (x, y), 15)


def main():
    run = True
    clock = pygame.time.Clock()
    board = Board()
    turn = RED_PLAYER  # يبدأ اللاعب الأحمر
    selected_pos = None
    valid_moves = []
    moves_without_progress = 0

    while run:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                row, col = get_row_col_from_mouse(pygame.mouse.get_pos())

                # التحقق هل ضغط اللاعب على مربع يمثل نهاية حركة قانونية
                chosen_move = next((m for m in valid_moves if m.end == (row, col)), None)

                if chosen_move is not None:
                    # تحديث عداد التعادل (40 حركة بدون تقدم)
                    moved_piece = board.get(*chosen_move.start)
                    if chosen_move.is_capture() or not moved_piece.king:
                        moves_without_progress = 0
                    else:
                        moves_without_progress += 1

                    # تنفيذ الحركة وتبديل الدور
                    board = board.apply(chosen_move)
                    turn = opponent(turn)
                    selected_pos = None
                    valid_moves = []

                    # التحقق من الفوز أو التعادل
                    result = board.winner(turn, moves_without_progress)
                    if result is not None:
                        print(f"Game Over! Result: {result}")
                else:
                    # عرض الحركات المتاحة للقطعة المضغوط عليها
                    moves = board.get_moves_from(turn, row, col)
                    if moves:
                        selected_pos = (row, col)
                        valid_moves = moves
                    else:
                        selected_pos = None
                        valid_moves = []

        draw_game(WIN, board, valid_moves, selected_pos)
        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()