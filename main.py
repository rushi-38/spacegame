import random
import pygame
from pygame import mixer

pygame.init()

# Screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Invaders_rushi_38")
icon = pygame.image.load("ufo.png").convert_alpha()
pygame.display.set_icon(icon)

# Background
background = pygame.image.load("space.png").convert_alpha()

def background_image():
    screen.blit(background, (0, 0))

# Background music
mixer.music.load("background.wav")
mixer.music.play(-1)

# Player
playerimg = pygame.image.load("spaceship.png").convert_alpha()
playerx = 370
playery = 480
player_change = 0

def player(x, y):
    screen.blit(playerimg, (x, y))

# Enemy
enemyimg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change = []
num_of_enemies = 10

for i in range(num_of_enemies):
    enemyimg.append(pygame.image.load("aliens.png").convert_alpha())
    enemyx.append(random.randint(0, 736))
    enemyy.append(random.randint(50, 150))
    enemyx_change.append(0.3)
    enemyy_change.append(40)

def enemy(x, y, i):
    screen.blit(enemyimg[i], (x, y))

# Bullet
bulletimg = pygame.image.load("bullet.png").convert_alpha()
bulletx = 0
bullety = 480
bullety_change =0.5
bullet_state = "ready"

# Score
score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)

def show_score(x, y):
    score = font.render("Score: " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

# Game Over
def game_over_text():
    over_font = pygame.font.Font("freesansbold.ttf", 64)
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))
    show_score(300, 350)

# Bullet firing
def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletimg, (x + 16, y + 10))

# Collision detection
def iscollision(ex, ey, bx, by):
    distance = ((ex - bx) ** 2 + (ey - by) ** 2) ** 0.5
    return distance < 27

# Game loop
running = True
while running:
    screen.fill((0, 0, 0))
    background_image()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Key pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_change = -0.3
            if event.key == pygame.K_RIGHT:
                player_change = 0.3
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_sound = mixer.Sound("laser.wav")
                    bullet_sound.play()
                    bulletx = playerx
                    fire_bullet(bulletx, bullety)

        # Key released
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_RIGHT, pygame.K_LEFT):
                player_change = 0

    # Bullet movement
    if bullet_state == "fire":
        fire_bullet(bulletx, bullety)
        bullety -= bullety_change
    if bullety <= 0:
        bullety = 480
        bullet_state = "ready"

    # Player movement
    playerx += player_change
    playerx = max(0, min(playerx, 736))

    # Enemy movement
    for i in range(num_of_enemies):
        if enemyy[i] > 444:
            for j in range(num_of_enemies):
                enemyy[j] = 2000
            game_over_text()
            break

        enemyx[i] += enemyx_change[i]
        if enemyx[i] <= 0:
            enemyx_change[i] = 0.3
            enemyy[i] += enemyy_change[i]
        elif enemyx[i] >= 736:
            enemyx_change[i] = -0.3
            enemyy[i] += enemyy_change[i]

        # Collision
        if iscollision(enemyx[i], enemyy[i], bulletx, bullety):
            explosion_sound = mixer.Sound("explosion.wav")
            explosion_sound.play()
            bullety = 480
            bullet_state = "ready"
            enemyx[i] = random.randint(0, 736)
            enemyy[i] = random.randint(50, 150)
            score_value += 1

        enemy(enemyx[i], enemyy[i], i)

    show_score(10, 10)
    player(playerx, playery)
    pygame.display.update()
