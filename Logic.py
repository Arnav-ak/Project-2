import pygame
import time
import GUI
import CSV

#Maze Map (W = Walls, E = End)
Level_Map = [
    "WWWWWWWWWWWWWWWWWWWW",
    "W                  W",
    "W WWWWWWWWWWWWWWWW W",
    "W W                W",
    "W W WWWWWWWW WWWWW W",
    "W W W            W W",
    "W W WWWWWWWWWWWWW  W",
    "W    W           W E",
    "WWWWWWWWWWWWWWWWWWWW",
]

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, size):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, walls):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.walls = walls
        self.speed = 5

    def update(self, keys):
        dx, dy = 0, 0
        if keys[pygame.K_LEFT]:
            self.rect.x -= dx
        if keys[pygame.K_RIGHT]:
            self.rect.x += dx
        if keys[pygame.K_UP]:
            self.rect.y -= dy
        if keys[pygame.K_DOWN]:
            self.rect.y += dy

        #X movement and collision
        self.rect.x += dx
        wall_hits = pygame.sprite.spritecollide(self, self.walls, False)
        for wall in wall_hits:
            if dx > 0:
                self.rect.right = wall.rect.left
            if dx < 0:
                self.rect.left = wall.rect.right

        #Y movement and Collision
        self.rect.y += dy
        wall_hits = pygame.sprite.spritecollide(self, self.walls, False)
        for wall in wall_hits:
            if dy > 0:
                self.rect.right = wall.rect.top
            if dy < 0:
                self.rect.left = wall.rect.bottom