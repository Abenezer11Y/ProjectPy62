import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Two Sprites Game")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

SPRITE_WIDTH = 50
SPRITE_HEIGHT = 50
SPRITE_SPEED = 5
COLOR_CHANGE_SPEED = 500 # Change this number (in milliseconds) to control speed

class Player(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        self.image = pygame.Surface([SPRITE_WIDTH, SPRITE_HEIGHT])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.last_color_update = pygame.time.get_ticks()

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= SPRITE_SPEED
        if keys[pygame.K_RIGHT]:
            self.rect.x += SPRITE_SPEED
        if keys[pygame.K_UP]:
            self.rect.y -= SPRITE_SPEED
        if keys[pygame.K_DOWN]:
            self.rect.y += SPRITE_SPEED
        
        current_time = pygame.time.get_ticks()
        if current_time - self.last_color_update > COLOR_CHANGE_SPEED:
            new_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            self.image.fill(new_color)
            self.last_color_update = current_time
        
        self.rect.x = max(0, min(self.rect.x, 800 - SPRITE_WIDTH))
        self.rect.y = max(0, min(self.rect.y, 600 - SPRITE_HEIGHT))

class StaticSprite(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        self.image = pygame.Surface([SPRITE_WIDTH, SPRITE_HEIGHT])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.last_color_update = pygame.time.get_ticks()

    def update(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_color_update > COLOR_CHANGE_SPEED:
            new_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            self.image.fill(new_color)
            self.last_color_update = current_time

player_sprite = Player(RED, 100, 100)
static_sprite = StaticSprite(BLUE, 400, 300)

all_sprites = pygame.sprite.Group()
all_sprites.add(player_sprite)
all_sprites.add(static_sprite)

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.update()

    screen.fill(WHITE)
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()