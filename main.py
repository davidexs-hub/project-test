import Pygame
import random

# --- НАЛАШТУВАННЯ ---
WIDTH, HEIGHT = 800, 600
PADDLE_WIDTH, PADDLE_HEIGHT = 20, 100
BALL_SIZE = 20
BALL_SPEED = 5
PADDLE_SPEED = 7

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Пінг-Понг (Локальна версія)")
clock = pygame.time.Clock()

# --- ШРИФТИ ---
font_main = pygame.font.Font(None, 36)
font_win = pygame.font.Font(None, 72)

# --- ЗАВАНТАЖЕННЯ ЗОБРАЖЕНЬ (з обробкою помилок) ---
try:
    BG_IMG = pygame.transform.scale(pygame.image.load('images/Board.png'), (WIDTH, HEIGHT))
    PLAYER1_IMG = pygame.transform.scale(pygame.image.load('images/Player1.png'), (PADDLE_WIDTH, PADDLE_HEIGHT))
    PLAYER2_IMG = pygame.transform.scale(pygame.image.load('images/Player2.png'), (PADDLE_WIDTH, PADDLE_HEIGHT))
    BALL_IMG = pygame.transform.scale(pygame.image.load('images/Ball.png'), (BALL_SIZE, BALL_SIZE))
    SCORE_BAR_LEFT = pygame.transform.scale(pygame.image.load('images/ScoreBar.png'), (350, 60))
    SCORE_BAR_RIGHT = pygame.transform.flip(pygame.transform.scale(pygame.image.load('images/ScoreBar.png'), (350, 60)),
                                            True, False)
    HAS_ASSETS = True
except:
    print("Зображення не знайдено, використовуються стандартні фігури.")
    HAS_ASSETS = False


# --- СТАН ГРИ ---
def reset_ball():
    return {
        "x": WIDTH // 2 - BALL_SIZE // 2,
        "y": HEIGHT // 2 - BALL_SIZE // 2,
        "vx": BALL_SPEED * random.choice([-1, 1]),
        "vy": BALL_SPEED * random.choice([-1, 1])
    }


paddles = [HEIGHT // 2 - PADDLE_HEIGHT // 2, HEIGHT // 2 - PADDLE_HEIGHT // 2]
scores = [0, 0]
ball = reset_ball()
game_over = False
winner = None

# --- ГОЛОВНИЙ ЦИКЛ ---
running = True
while running:
    screen.fill((0, 0, 0))

    # 1. Обробка подій
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if e.type == pygame.KEYDOWN and game_over:
            if e.key == pygame.K_r:  # Рестарт гри
                scores = [0, 0]
                ball = reset_ball()
                game_over = False
                winner = None

    if not game_over:
        # 2. Керування
        keys = pygame.key.get_pressed()
        # Гравець 1 (W/S)
        if keys[pygame.K_w] and paddles[0] > 60:
            paddles[0] -= PADDLE_SPEED
        if keys[pygame.K_s] and paddles[0] < HEIGHT - PADDLE_HEIGHT:
            paddles[0] += PADDLE_SPEED
        # Гравець 2 (Стрілки)
        if keys[pygame.K_UP] and paddles[1] > 60:
            paddles[1] -= PADDLE_SPEED
        if keys[pygame.K_DOWN] and paddles[1] < HEIGHT - PADDLE_HEIGHT:
            paddles[1] += PADDLE_SPEED

        # 3. Логіка м'яча
        ball['x'] += ball['vx']
        ball['y'] += ball['vy']

        # Відскок від стін (верх/ніж)
        if ball['y'] <= 60 or ball['y'] >= HEIGHT - BALL_SIZE:
            ball['vy'] *= -1

        # Колізії з ракетками
        # Ліва ракетка
        if ball['vx'] < 0:
            if 20 <= ball['x'] <= 40 and paddles[0] <= ball['y'] <= paddles[0] + PADDLE_HEIGHT:
                ball['vx'] *= -1
        # Права ракетка
        else:
            if WIDTH - 40 - BALL_SIZE <= ball['x'] <= WIDTH - 20 - BALL_SIZE and paddles[1] <= ball['y'] <= paddles[
                1] + PADDLE_HEIGHT:
                ball['vx'] *= -1

        # Голи
        if ball['x'] < 0:
            scores[1] += 1
            ball = reset_ball()
        elif ball['x'] > WIDTH:
            scores[0] += 1
            ball = reset_ball()

        # Перевірка на перемогу
        if scores[0] >= 10:
            game_over = True
            winner = "Гравець 1"
        elif scores[1] >= 10:
            game_over = True
            winner = "Гравець 2"

    # 4. Малювання
    if HAS_ASSETS:
        screen.blit(BG_IMG, (0, 0))
        screen.blit(SCORE_BAR_LEFT, (0, 0))
        screen.blit(SCORE_BAR_RIGHT, (450, 0))
        screen.blit(PLAYER1_IMG, (20, paddles[0]))
        screen.blit(PLAYER2_IMG, (WIDTH - 40, paddles[1]))
        screen.blit(BALL_IMG, (ball['x'], ball['y']))
    else:
        # Якщо картинок немає — малюємо прямокутники
        pygame.draw.rect(screen, (255, 255, 255), (20, paddles[0], PADDLE_WIDTH, PADDLE_HEIGHT))
        pygame.draw.rect(screen, (255, 255, 255), (WIDTH - 40, paddles[1], PADDLE_WIDTH, PADDLE_HEIGHT))
        pygame.draw.ellipse(screen, (255, 255, 0), (ball['x'], ball['y'], BALL_SIZE, BALL_SIZE))

    # Рахунок
    score_text = font_main.render(f"{scores[0]} : {scores[1]}", True, (255, 255, 255))
    screen.blit(score_text, (WIDTH // 2 - 25, 20))

    # Екран перемоги
    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        win_text = font_win.render(f"{winner} Переміг!", True, (255, 215, 0))
        screen.blit(win_text, win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))

        hint_text = font_main.render("Натисніть 'R' для рестарту", True, (255, 255, 255))
        screen.blit(hint_text, hint_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))

    pygame.display.update()
    clock.tick(60)

pygame.quit()