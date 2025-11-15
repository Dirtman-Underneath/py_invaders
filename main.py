# Imports
import pygame
import random
from classes import Entity
from functions import WaveGen, DrawText, EnemyAttack
from window_settings import window
from sprites import bullet_sprite, blockade_sprite_1, blockade_sprite_2, blockade_sprite_3, blockade_sprite_4
from groups_and_objects import enemy, enemies_alive, bullet, tank, enemies_dead, barrier_group, enemy_bullet

# Game vars
enemy_alive = True
direction = "left"
enemy_num = int(input("Enter number of enemies(recommended 45):"))
WaveGen(enemy.image, enemy.rect.x, enemy.rect.y, enemy_num, enemies_alive) # Generates wave of enemies and returns a 2d array of locations
movedown = False
game_speed = 60
at_edge = False
enemy_bullet_y = 100

# Pygame setup
pygame.init()

# Text and font colour
white = (255, 255, 255)
font = pygame.font.SysFont('Bauhaus 93',60)

# Clock and fps
clock = pygame.time.Clock()
fps = 60

# Game loop
ticks = 0
window_running = True
game_running = False
score = 0
while window_running:
    
    player_input = pygame.key.get_pressed()
    # Quit functionality to close the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            DrawText(f"Game Over", font, white, 0, 300, window)
            window_running = False


    # Title screen
    DrawText(f"Press space to play.", font, white, 300, 500, window)
    DrawText(f"Press the red X to close game.", font, white, 100, 650, window)
    pygame.display.update()

    # Press start        
    player_input = pygame.key.get_pressed()
    if player_input[pygame.K_SPACE]:
        game_running = True

    while game_running:

        # Increases ticks
        ticks += 1

        # Quit functionality to pause game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_running = False
        
        # Re draws background
        window.fill('black')

        # Checks for input and moves player
        player_input = pygame.key.get_pressed()
        if player_input[pygame.K_LEFT]:
            tank.moveleft()
        elif player_input[pygame.K_RIGHT]:
            tank.moveright()
        if player_input[pygame.K_SPACE] and not bullet.fired:
            bullet.fire(tank.rect.top, tank.rect.centerx)

        # Moves bullet if fired
        if bullet.fired == True:
            bullet.rect.y -= 9
        if enemy_bullet.fired == True:
            enemy_bullet.rect.y += 9
        elif enemy_bullet.fired == False:
            enemy_bullet.rect.x = 100000

        # Stops bullet from going out of bounds
        if bullet.rect.y < 0:
            bullet.fired = False
            bullet.rect.y = 950
            bullet.image = bullet_sprite
        if enemy_bullet.rect.y > 1000:
            enemy_bullet.fired = False

        # Checks collision for bullet against enemies
        for Entity in enemies_alive:
            if bullet.rect.colliderect(Entity.rect):
                bullet.fired = False
                bullet.rect.x -=15
                bullet.rect.y = 950
                Entity.alive = False
                score += 100

        # Checks collision for bullet against enemies
        for block in barrier_group:
            if bullet.rect.colliderect(block.rect):
                bullet.fired = False
                bullet.rect.x -=15
                bullet.rect.y = 950

        # Checks collision for enemy bullet
        if enemy_bullet.rect.colliderect(tank.rect):
            enemy_bullet.fired = False
            game_running = False
            window_running = False
        for block in barrier_group:
            if enemy_bullet.rect.colliderect(block.rect):
                enemy_bullet.fired = False
                block.dmg += 1

        # Applies Barrier damage
        for block in barrier_group:
            if block.dmg == 1:
                block.image = blockade_sprite_1
            elif block.dmg == 2:
                block.image = blockade_sprite_2
            elif block.dmg == 3:
                block.image = blockade_sprite_3
            elif block.dmg == 4:
                block.image = blockade_sprite_4
            elif block.dmg > 4:
                block.remove(barrier_group)

        # Removes dead enemies
        for enemy in enemies_alive:
            if enemy.alive == False:
                enemies_alive.remove(enemy)
                enemies_dead.add(enemy)

        # Side movement frames
        if ticks%game_speed == 0 and not at_edge:
            for enemy in enemies_alive:
                if direction == "left":
                    enemy.rect.x -= 20
                else:
                    enemy.rect.x += 20

            # Checks if at edge
            for enemy in enemies_alive:
                if enemy.rect.x > 740:
                    at_edge = True
                if enemy.rect.x < 20:
                    at_edge = True
            if not enemy_bullet.fired:
                num = random.randint(0,2)
                positions = EnemyAttack(enemies_alive)
                if num == 1:
                    enemy_bullet.fire(enemy_bullet_y, positions+20)

        # Down movement frames
        if ticks%game_speed == 0 and at_edge:
            enemy_bullet_y += 30
            if direction == "left":
                direction = "right"
            else:
                direction = "left"
            for enemy in enemies_alive:
                enemy.rect.y += 30
            at_edge = False

        # Stops player from going out of bounds
        if tank.rect.left < 0:
            tank.rect.x = 0
        if tank.rect.right > 800:
            tank.rect.x = 740

        # Shows player and enemies + bullets
        window.blit(tank.image,tank.rect)
        enemies_alive.draw(window)
        barrier_group.draw(window)

        if bullet.fired == True:
            window.blit(bullet.image, bullet.rect)
        if enemy_bullet.fired == True:
            window.blit(enemy_bullet.image, enemy_bullet.rect)

        # Shows score
        DrawText(f"Score: {score}", font, white, 10, 950, window)
        
        # Ends game if enemy reaches the ground
        for enemy in enemies_alive:
            if enemy.rect.y > 800:
                window_running = False
                game_running = False

        # Ends game if no enemies left
        if not enemies_alive:
            window_running = False
            game_running = False

        # Updates window
        pygame.display.update()
        clock.tick(fps) / 1000
pygame.quit()
