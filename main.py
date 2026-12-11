
import pygame
from game import Game2048

# Initialize Pygame
pygame.init()

# Window settings
WIDTH = 500
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Puzzle Suite | 2048")

clock = pygame.time.Clock()

# Colors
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

# Fonts
title_font = pygame.font.SysFont("Arial", 55, bold=True)
font = pygame.font.SysFont("Arial", 32, bold=True)
small_font = pygame.font.SysFont("Arial", 20)

# Create game
game = Game2048()


def draw():

    screen.fill(BG)

    # Title
    title = title_font.render("2048", True, DARK)
    screen.blit(title, (25, 20))

    # Score
    score = small_font.render(
        f"Score: {game.score}", True, DARK
    )
    screen.blit(score, (350, 45))

    # Board background
    pygame.draw.rect(
        screen,
        BOARD,
        (20, 120, 460, 460),
        border_radius=8
    )

    # Draw tiles
    for r in range(4):
        for c in range(4):

            value = game.board[r][c]

            x = 30 + c * 115
            y = 130 + r * 115

            color = TILE_COLORS.get(
                value, (60, 58, 50)
            ) if value else EMPTY

            pygame.draw.rect(
                screen,
                color,
                (x, y, 105, 105),
                border_radius=6
            )

            if value:

                text_color = DARK if value <= 4 else WHITE

                tile_text = font.render(
                    str(value), True, text_color
                )

                rect = tile_text.get_rect(
                    center=(x + 52, y + 52)
                )

                screen.blit(tile_text, rect)

    # Instructions
    instructions = small_font.render(
        "Arrow Keys: Move | R: Restart | ESC: Exit",
        True,
        DARK
    )

    screen.blit(instructions, (25, 600))

    # Win message
    if game.has_won():

        message = font.render(
            "YOU REACHED 2048!",
            True,
            (30, 140, 60)
        )

        screen.blit(
            message,
            message.get_rect(center=(250, 95))
        )

    # Game over message
    elif game.is_game_over():

        message = font.render(
            "GAME OVER!",
            True,
            (200, 40, 40)
        )

        screen.blit(
            message,
            message.get_rect(center=(250, 95))
        )

    pygame.display.flip()


# Main game loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key == pygame.K_r:
                game.restart()

            elif not game.is_game_over() and not game.has_won():

                if event.key == pygame.K_LEFT:
                    game.move("left")

                elif event.key == pygame.K_RIGHT:
                    game.move("right")

                elif event.key == pygame.K_UP:
                    game.move("up")

                elif event.key == pygame.K_DOWN:
                    game.move("down")

    draw()
    clock.tick(60)

pygame.quit()
      
