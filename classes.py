import pygame

# Entity class
class Entity(pygame.sprite.Sprite):

    def __init__(self,x, y, sprite):
        pygame.sprite.Sprite.__init__(self)
        self.image = sprite
        self.rect = self.image.get_rect()
        self.y = y
        self.x = x
        self.rect.center = [self.x, self.y]
        self.alive = True
    
    # Movement functions
    def moveleft(self):
        self.rect.x -= 5
    
    def moveright(self):
        self.rect.x += 5

# Projectile class
class Projectile(pygame.sprite.Sprite):

    def __init__(self, x, y,isenemy):
        pygame.sprite.Sprite.__init__(self)
        if isenemy == True:
            bullet_sprite = pygame.image.load("sprites/enemy_bullet.png").convert_alpha()
        else:
            bullet_sprite = pygame.image.load("sprites/bullet.png").convert_alpha()
        self.fired = False
        self.image = bullet_sprite
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.center = [self.x, self.y]

    def fire(self, player_top, player_center):
        self.rect.bottom = player_top
        self.rect.centerx = player_center
        self.fired = True

# Barrier class
class Barrier(pygame.sprite.Sprite):

    def __init__(self, x, y, sprite):
        pygame.sprite.Sprite.__init__(self)
        self.image = sprite
        self.fired = False
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.center = [self.x, self.y]
        self.dmg = 0