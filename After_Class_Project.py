import random
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Invaders")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

NUM_ENEMIES = 7
PLAYER_SPEED = 6


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill((60, 200, 90))  # green square
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 80))

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            self.rect.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            self.rect.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            self.rect.y += PLAYER_SPEED
        self.rect.clamp_ip(screen.get_rect())  # stay inside the window


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((220, 60, 60))  # red square
        self.rect = self.image.get_rect()
        self.move_to_random_spot()

    def move_to_random_spot(self):
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = random.randint(0, HEIGHT - self.rect.height)


player = Player()
enemies = pygame.sprite.Group([Enemy() for _ in range(NUM_ENEMIES)])
score = 0

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player.update(pygame.key.get_pressed())

    # Touching an enemy: +1 score and move that enemy
    for enemy in pygame.sprite.spritecollide(player, enemies, False):
        score += 1
        enemy.move_to_random_spot()

    screen.fill((15, 15, 40))
    enemies.draw(screen)
    screen.blit(player.image, player.rect)
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()

pygame.quit()