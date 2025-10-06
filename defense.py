import pygame
import math
from config import *

def dist(x1, y1, x2, y2):
    return math.sqrt(abs(x2 - x1) ** 2 + abs(y2 - y1) ** 2)

class Defense:

    def __init__(self, x, y, image, socle, firing_image, rotate_speed, sound):
        self.x = x
        self.y = y
        self.last_shot = float('inf')
        self.last_shot_coord = (self.x + 64, self.y - 64)
        self.rotate_speed = rotate_speed
        self.target_angle = 0
        self.angle = 0
        self.shoot_flash_timer = 100
        self.gun_sound = sound

        self.firing_image = firing_image
        self.image = image
        self.socle = socle
    
    def fire(self, attack_team, now, money):

        if abs(self.last_shot - now) > self.cooldown:
            for individual in attack_team:
                if dist(self.x, self.y, individual.x, individual.y) <= self.range:


                    cx, cy = self.x + 32, self.y + 32
                    tx, ty = individual.x + 32, individual.y + 32

                    # --- Calcul de l'angle cible ---
                    dx = abs(tx - cx)
                    dy = abs(ty - cy)

                    if tx <= self.x and ty <= self.y:
                        self.target_angle = math.degrees(math.acos(dy / math.sqrt(dx ** 2 + dy ** 2)))
                    elif tx <= self.x and ty >= self.y:
                        self.target_angle = 180 - math.degrees(math.acos(dy / math.sqrt(dx ** 2 + dy ** 2)))
                    elif tx >= self.x and ty <= self.y:
                        self.target_angle = -math.degrees(math.acos(dy / math.sqrt(dx ** 2 + dy ** 2)))
                    else:
                        self.target_angle = 180 + math.degrees(math.acos(dy / math.sqrt(dx ** 2 + dy ** 2)))



                    if 0 <= abs(self.target_angle - self.angle) < 1:
                        individual.health -= self.damage
                        self.gun_sound.play()
                        if individual.health <= 0:
                            money += individual.reward
                            attack_team.remove(individual)
                        self.last_shot = now
                        self.last_shot_coord = (individual.x , individual.y)
                    return money
        return money
    
    def draw(self, screen, now):
        cx, cy = self.x + 32, self.y + 32

        # --- Rotation avec vitesse ---
        delta = (self.target_angle - self.angle + 180) % 360 - 180  # plus court chemin

        if abs(delta) < self.rotate_speed:
            self.angle = self.target_angle
        else:
            self.angle += self.rotate_speed * (1 if delta > 0 else -1)
            self.angle %= 360  # boucle entre 0 et 360

        # --- Affichage socle fixe ---
        screen.blit(self.socle, (self.x, self.y))

        # --- Affichage image tournée ---
        if abs(self.last_shot - now) < self.shoot_flash_timer:
            rotated_image = pygame.transform.rotate(self.firing_image, self.angle)
        else:
            rotated_image = pygame.transform.rotate(self.image, self.angle)
        rect = rotated_image.get_rect(center=(cx, cy))
        screen.blit(rotated_image, rect)
    
    def __eq__(self, value):
        if type(value) == tuple:
            return value == (self.x, self.y)
        return (value.x, value.y) == (self.x, self.y)
    
    def draw_range(self, screen):
        pygame.draw.circle(screen, WHITE, center=(self.x + 32, self.y + 32), radius=self.range, width=2)

class Gatling(Defense):

    def __init__(self, x, y, gat_turret, gat_base, firing_image, sound):
        super().__init__(x, y, gat_turret, gat_base, firing_image, GAT_ROTATE_SPEED, sound)
        self.range = GAT_RANGE
        self.damage = GAT_DAMAGE
        self.cooldown = GAT_COOLDOWN
        self.upgrade_price = GAT_UPGRADE_PRICE
        self.sell_price = GAT_SELL_PRICE
        self.rarity = "co"
        self.type = "gatling"

class Canon(Defense):

    def __init__(self, x, y, can_turret, can_base, firing_image, sound):
        super().__init__(x, y, can_turret, can_base, firing_image, CAN_ROTATE_SPEED, sound)
        self.range = CAN_RANGE
        self.damage = CAN_DAMAGE
        self.cooldown = CAN_COOLDOWN
        self.upgrade_price = CAN_UPGRADE_PRICE
        self.sell_price = CAN_SELL_PRICE
        self.rarity = "co"
        self.type = "canon"

class Laser(Defense):

    def __init__(self, x, y, las_turret, las_base, firing_image, sound):
        super().__init__(x, y, las_turret, las_base, firing_image, LAS_ROTATE_SPEED, sound)
        self.range = LAS_RANGE
        self.damage = LAS_DAMAGE
        self.cooldown = LAS_COOLDOWN
        self.upgrade_price = LAS_UPGRADE_PRICE
        self.sell_price = LAS_SELL_PRICE
        self.rarity = "un"
        self.type = "laser"

class Egun(Defense):

    def __init__(self, x, y, egun_turret, egun_base, firing_image, sound):
        super().__init__(x, y, egun_turret, egun_base, firing_image, EGU_ROTATE_SPEED, sound)
        self.range = EGU_RANGE
        self.damage = EGU_DAMAGE
        self.cooldown = EGU_COOLDOWN
        self.upgrade_price = EGU_UPGRADE_PRICE
        self.sell_price = EGU_SELL_PRICE
        self.rarity = "ra"
        self.type = "egun"