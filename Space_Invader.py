import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
FPS = 60
PLAYER_SIZE = 64             # change these to resize the sprites
ENEMY_SIZE = 48
BULLET_SIZE = 32
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_LIMIT_Y = 340          # an invader below this line has sneaked past
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
PLAYER_SPEED = 5
BULLET_SPEED_Y = 10
NUM_OF_ENEMIES = 6
START_LIVES = 3
POINTS_PER_LEVEL = 5
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

background = pygame.image.load("Space invader bg.jpg")
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_icon(pygame.image.load("Blinky boy.png"))


def load_sprite(filename, size):
    image = pygame.image.load(filename).convert_alpha()
    image = image.subsurface(image.get_bounding_rect())   # trim empty edges
    scale = size / max(image.get_size())                  # keep the shape
    width = round(image.get_width() * scale)
    height = round(image.get_height() * scale)
    return pygame.transform.smoothscale(image, (width, height))


playerImg = load_sprite("Rocket-removebg-preview.png", PLAYER_SIZE)
enemyImg = load_sprite("Crab-removebg-preview.png", ENEMY_SIZE)
bulletImg = load_sprite("Bullet-removebg-preview.png", BULLET_SIZE)

font = pygame.font.Font("freesansbold.ttf", 32)
over_font = pygame.font.Font("freesansbold.ttf", 64)


def new_enemy():
    return {
        "x": random.randint(0, SCREEN_WIDTH - ENEMY_SIZE),
        "y": random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX),
        "direction": random.choice([-1, 1]),
    }


def draw_text(text, text_font, color, x, y):
    screen.blit(text_font.render(text, True, color), (x, y))


def draw_centered(text, text_font, color, y):
    image = text_font.render(text, True, color)
    screen.blit(image, image.get_rect(center=(SCREEN_WIDTH // 2, y)))


def bullet_position():
    # centres the bullet on the rocket
    return bulletX + (playerImg.get_width() - bulletImg.get_width()) // 2, bulletY


def reset_game():
    global playerX, enemies, bulletX, bulletY, bullet_state, score, lives
    playerX = PLAYER_START_X
    enemies = [new_enemy() for _ in range(NUM_OF_ENEMIES)]
    bulletX = 0
    bulletY = PLAYER_START_Y
    bullet_state = "ready"
    score = 0
    lives = START_LIVES


reset_game()
running = True

while running:
    clock.tick(FPS)
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and bullet_state == "ready" and lives > 0:
                bulletX = playerX
                bullet_state = "fire"
            if event.key == pygame.K_r and lives == 0:
                reset_game()

    # Level and speeds go up every 5 points
    level = score // POINTS_PER_LEVEL + 1
    boost = level - 1
    player_speed = PLAYER_SPEED + boost * 0.5
    enemy_speed = ENEMY_SPEED_X + boost * 0.5
    bullet_speed = BULLET_SPEED_Y + boost

    if lives > 0:
        # Move with the arrow keys or A and D
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            playerX -= player_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            playerX += player_speed
        playerX = max(0, min(playerX, SCREEN_WIDTH - playerImg.get_width()))

        if bullet_state == "fire":
            bulletY -= bullet_speed
            if bulletY <= 0:
                bulletY = PLAYER_START_Y
                bullet_state = "ready"

        for i, enemy in enumerate(enemies):
            enemy["x"] += enemy_speed * enemy["direction"]
            if enemy["x"] <= 0:
                enemy["x"] = 0
                enemy["direction"] = 1
                enemy["y"] += ENEMY_SPEED_Y
            elif enemy["x"] >= SCREEN_WIDTH - ENEMY_SIZE:
                enemy["x"] = SCREEN_WIDTH - ENEMY_SIZE
                enemy["direction"] = -1
                enemy["y"] += ENEMY_SPEED_Y

            enemy_rect = enemyImg.get_rect(topleft=(enemy["x"], enemy["y"]))
            bullet_rect = bulletImg.get_rect(topleft=bullet_position())
            if bullet_state == "fire" and enemy_rect.colliderect(bullet_rect):
                bulletY = PLAYER_START_Y
                bullet_state = "ready"
                score += 1
                enemies[i] = new_enemy()
            elif enemy["y"] > ENEMY_LIMIT_Y:
                lives -= 1
                enemies[i] = new_enemy()
                if lives == 0:
                    break

    if lives > 0:
        for enemy in enemies:
            screen.blit(enemyImg, (enemy["x"], enemy["y"]))
        if bullet_state == "fire":
            screen.blit(bulletImg, bullet_position())
        screen.blit(playerImg, (playerX, PLAYER_START_Y))
    else:
        draw_centered("GAME OVER", over_font, WHITE, 220)
        draw_centered("Press R to play again", font, WHITE, 290)

    level = score // POINTS_PER_LEVEL + 1
    draw_text(f"Score : {score}", font, WHITE, 10, 10)
    draw_text(f"Level : {level}", font, WHITE, 330, 10)
    draw_text(f"Lives : {lives}", font, WHITE, 640, 10)
    if level >= 10:
        draw_centered("You reached level 10!", font, YELLOW, 65)

    pygame.display.update()

pygame.quit()