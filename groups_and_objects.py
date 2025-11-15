import pygame
from classes import Entity, Projectile, Barrier
from window_settings import window
from sprites import player_sprite, red_enemy_sprite, blockade_sprite

# Groups
enemies_alive = pygame.sprite.Group()
enemies_dead = pygame.sprite.Group()
enemy_bullets = pygame.sprite.Group()
barrier_group = pygame.sprite.Group()

# Objects
tank = Entity(window.get_width()/2, 850, player_sprite)
bullet = Projectile(window.get_width()/2,950,False)
enemy_bullet = Projectile(window.get_width()/2,500,True)
enemy = Entity(150, 50, red_enemy_sprite)
blockade = Barrier(100,740, blockade_sprite)
blockade2 = Barrier(300,740, blockade_sprite)
blockade3 = Barrier(500,740, blockade_sprite)
blockade4 = Barrier(700,740, blockade_sprite)

# Adds to group
barrier_group.add(blockade)
barrier_group.add(blockade2)
barrier_group.add(blockade3)
barrier_group.add(blockade4)