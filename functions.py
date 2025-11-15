from classes import Entity
import random

# Function for making waves of enemies
def WaveGen(sprite, x, y, enemy_num, enemies_alive):
    startx = x
    for _ in range(0,enemy_num):
        temp = Entity(x, y, sprite)
        enemies_alive.add(temp)
        x += 65
        if x > 700:
            x = startx
            y = y + 75

# For displaying score
def DrawText(text, font, text_col, x, y, window):
    img = font.render(text, True, text_col)
    window.blit(img, (x, y))

# Enemy bullet code
def EnemyAttack(enemies_alive):
    x_values = []
    for enemy in enemies_alive:
        x_values.append(enemy.rect.x)
        x_pos = random.choice(x_values)
    return x_pos