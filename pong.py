import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fonts
FONT = pygame.font.Font(pygame.font.get_default_font(), 36)
BIG_FONT = pygame.font.Font(pygame.font.get_default_font(), 72)

# Game constants
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 100
BALL_SIZE = 20

# AI settings
AI_START_SPEED = 6.0           # Increased by 1/3
AI_SPEED_INCREASE = 0.25       # Increment for both hits
AI_SPEED_MAX = 10.0            # Max AI speed
AI_SMOOTHING = 0.15            # Fraction of distance AI moves per frame

# Ball settings
BALL_SPEED = 5
BALL_SPEED_INCREASE = 0.5

# Game rules
WINNING_SCORE = 5

# Initialize clock
clock = pygame.time.Clock()


def draw_text_center(text, font, color, surface, y_offset=0):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    surface.blit(textobj, textrect)


def title_screen():
    while True:
        WIN.fill(BLACK)
        draw_text_center("PONG", BIG_FONT, WHITE, WIN, -50)
        draw_text_center("Press SPACE to Play", FONT, WHITE, WIN, 50)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return


def game_over_screen(winner):
    while True:
        WIN.fill(BLACK)
        draw_text_center(f"{winner} Wins!", BIG_FONT, WHITE, WIN, -50)
        draw_text_center("Press R to Restart or ESC to Quit", FONT, WHITE, WIN, 50)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def main_game():
    # Paddle positions
    player = pygame.Rect(50, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)
    ai = pygame.Rect(WIDTH - 65, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)
    ball = pygame.Rect(WIDTH // 2 - BALL_SIZE // 2, HEIGHT // 2 - BALL_SIZE // 2, BALL_SIZE, BALL_SIZE)

    # Ball direction
    ball_dx = random.choice([-1, 1])
    ball_dy = random.choice([-1, 1])
    ball_speed = BALL_SPEED
    ai_speed = AI_START_SPEED

    # Scores
    player_score = 0
    ai_score = 0

    while True:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Player movement using mouse
        mouse_y = pygame.mouse.get_pos()[1]
        player.centery = mouse_y
        if player.top < 0:
            player.top = 0
        if player.bottom > HEIGHT:
            player.bottom = HEIGHT

        # Smooth AI movement towards ball
        ai_target = ball.centery
        ai_delta = (ai_target - ai.centery) * AI_SMOOTHING
        if ai_delta > 0:
            ai.y += min(ai_speed, ai_delta)
        elif ai_delta < 0:
            ai.y += max(-ai_speed, ai_delta)

        if ai.top < 0:
            ai.top = 0
        if ai.bottom > HEIGHT:
            ai.bottom = HEIGHT

        # Ball movement
        ball.x += ball_dx * ball_speed
        ball.y += ball_dy * ball_speed

        # Wall collision
        if ball.top <= 0:
            ball.top = 0
            ball_dy *= -1
        elif ball.bottom >= HEIGHT:
            ball.bottom = HEIGHT
            ball_dy *= -1

        # Paddle collision
        if ball.colliderect(player):
            ball.left = player.right
            ball_dx = 1
            ball_speed += BALL_SPEED_INCREASE
            ai_speed = min(ai_speed + AI_SPEED_INCREASE, AI_SPEED_MAX)
        elif ball.colliderect(ai):
            ball.right = ai.left
            ball_dx = -1
            ball_speed += BALL_SPEED_INCREASE
            # Increase AI speed for its own successful hit
            ai_speed = min(ai_speed + AI_SPEED_INCREASE, AI_SPEED_MAX)

        # Score check
        if ball.left <= 0:
            ai_score += 1
            ball_speed = BALL_SPEED
            ai_speed = AI_START_SPEED
            ball.center = (WIDTH // 2, HEIGHT // 2)
            ball_dx, ball_dy = random.choice([-1, 1]), random.choice([-1, 1])
            pygame.time.wait(1000)
        elif ball.right >= WIDTH:
            player_score += 1
            ball_speed = BALL_SPEED
            ai_speed = AI_START_SPEED
            ball.center = (WIDTH // 2, HEIGHT // 2)
            ball_dx, ball_dy = random.choice([-1, 1]), random.choice([-1, 1])
            pygame.time.wait(1000)

        # Check winner
        if player_score == WINNING_SCORE:
            return "Player"
        elif ai_score == WINNING_SCORE:
            return "Computer"

        # Drawing
        WIN.fill(BLACK)
        pygame.draw.rect(WIN, WHITE, player)
        pygame.draw.rect(WIN, WHITE, ai)
        pygame.draw.ellipse(WIN, WHITE, ball)
        pygame.draw.aaline(WIN, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))

        # Score display
        score_text = FONT.render(f"{player_score} - {ai_score}", True, WHITE)
        WIN.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

        pygame.display.flip()
        clock.tick(60)


def main():
    while True:
        title_screen()
        winner = main_game()
        restart = game_over_screen(winner)
        if not restart:
            break


if __name__ == "__main__":
    main()
