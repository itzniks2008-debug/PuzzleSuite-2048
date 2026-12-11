
import pygame
from game import Game2048
from solver import ExpectimaxSolver

pygame.init()

WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Puzzle Suite - 2048")

clock = pygame.time.Clock()

BG = (250, 248, 239)
BOARD = (187, 173, 160)
EMPTY = (205, 193, 180)
DARK = (119, 110, 101)
WHITE = (255, 255, 255)

TILE_COLORS = {
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46)
}

title_font = pygame.font.SysFont("Arial", 48, bold=True)
font = pygame.font.SysFont("Arial", 30, bold=True)
small_font = pygame.font.SysFont("Arial", 19)

game = Game2048()
solver = ExpectimaxSolver(depth=2)

ai_mode = False
ai_timer = 0


def draw():

    screen.fill(BG)

    title = title_font.render("2048", True, DARK)
    screen.blit(title, (25, 20))

    score = small_font.render(
        f"Score: {game.score}", True, DARK
    )
    screen.blit(score, (350, 42))

    pygame.draw.rect(
        screen, BOARD, (20, 120, 460, 460),
        border_radius=8
    )

    for r in range(4):
        for c in range(4):

            value = game.board[r][c]

            x = 30 + c * 115
            y = 130 + r * 115

            color = TILE_COLORS.get(
                value, (60, 58, 50)
            ) if value else EMPTY

            pygame.draw.rect(
                screen, color, (x, y, 105, 105),
                border_radius=6
            )

            if value:
                tile_font = pygame.font.SysFont(
                    "Arial",
                    30 if value < 1000 else 23,
                    bold=True
                )

                text_color = DARK if value <= 4 else WHITE
                text = tile_font.render(
                    str(value), True, text_color
                )

                screen.blit(
                    text,
                    text.get_rect(center=(x + 52, y + 52))
                )

    status = "AI PLAYING" if ai_mode else "MANUAL MODE"

    status_text = small_font.render(status, True, DARK)
    screen.blit(status_text, (175, 595))

    pygame.draw.rect(
        screen, (70, 130, 180), (30, 630, 210, 45),
        border_radius=8
    )

    ai_text = small_font.render(
        "STOP AI" if ai_mode else "AI PLAY",
        True, WHITE
    )
    screen.blit(ai_text, (95, 642))

    pygame.draw.rect(
        screen, (100, 150, 100), (260, 630, 210, 45),
        border_radius=8
    )

    restart_text = small_font.render(
        "RESTART", True, WHITE
    )
    screen.blit(restart_text, (320, 642))

    if game.has_won():
        message = font.render(
            "YOU REACHED 2048!", True, (30, 140, 60)
        )
        screen.blit(
            message, message.get_rect(center=(250, 95))
        )

    elif game.is_game_over():
        message = font.render(
            "GAME OVER!", True, (200, 40, 40)
        )
        screen.blit(
            message, message.get_rect(center=(250, 95))
        )

    pygame.display.flip()


running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos

            if 630 <= y <= 675:

                if 30 <= x <= 240:
                    ai_mode = not ai_mode

                elif 260 <= x <= 470:
                    game.restart()
                    ai_mode = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key == pygame.K_r:
                game.restart()
                ai_mode = False

            elif not ai_mode and not game.is_game_over() and not game.has_won():

                if event.key == pygame.K_LEFT:
                    game.move("left")

                elif event.key == pygame.K_RIGHT:
                    game.move("right")

                elif event.key == pygame.K_UP:
                    game.move("up")

                elif event.key == pygame.K_DOWN:
                    game.move("down")

    if (
        ai_mode
        and not game.is_game_over()
        and not game.has_won()
    ):

        ai_timer += clock.get_time()

        if ai_timer >= 350:
            direction = solver.best_move(game.board)

            if direction:
                game.move(direction)

            ai_timer = 0

    draw()
    clock.tick(60)

pygame.quit()
                    
