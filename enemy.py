import pygame
from config import *

class Enemy:
    
    def __init__(self, health, image, speed, reward):
        self.x = START_COORDS[0]
        self.y = START_COORDS[1]
        self.direction = PATH[START_COORDS]
        self.speed = speed
        self.health = health
        self.image = image
        self.reward = reward

    def draw(self, screen):

        screen.blit(self.image, (self.x, self.y))
        screen.blit(pygame.font.SysFont("Arial", 24).render(f"{self.health}", True, (255, 255, 255)), (self.x + 32, self.y + 32))

    def move(self):
        if ((self.x // 64) * 64, (self.y // 64) * 64) in PATH:
            if self.direction in ["R", "L"]:
                if ((self.x / 64) - int(str(self.x / 64).split(".")[0])) < (5 / 64):
                    if PATH[((self.x // 64) * 64, (self.y // 64) * 64)] != self.direction:
                        self.x = (self.x // 64) * 64
                        self.y = (self.y // 64) * 64
                        self.direction = PATH[((self.x // 64) * 64, (self.y // 64) * 64)]
            else:
                if ((self.y / 64) - int(str(self.y / 64).split(".")[0])) < (5 / 64):
                    if PATH[((self.x // 64) * 64, (self.y // 64) * 64)] != self.direction:
                        self.x = (self.x // 64) * 64
                        self.y = (self.y // 64) * 64
                        self.direction = PATH[((self.x // 64) * 64, (self.y // 64) * 64)]
        
        if self.direction == "U":
            self.y -= self.speed
        elif self.direction == "D":
            self.y += self.speed
        elif self.direction == "R":
            self.x += self.speed
        elif self.direction == "L":
            self.x -= self.speed
        elif self.direction == "F":
            self.speed = 0
        else:
            raise Exception("Direction issue in the path")

        return 0

class Goblin(Enemy):

    def __init__(self, image, reward):
        super().__init__(GOBLIN_HEALTH, image, GOBLIN_SPEED, reward)

class Lemming(Enemy):

    def __init__(self, image, reward):
        super().__init__(LEMMING_HEALTH, image, LEMMING_SPEED, reward)

class Blob(Enemy):

    def __init__(self, image, reward):
        super().__init__(BLOB_HEALTH, image, BLOB_SPEED, reward)
