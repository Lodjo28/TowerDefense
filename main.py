import pygame
import time
from config import *
from enemy import *
from game import Game

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Tauweur Daifence")

    # === Init Game ===
    current_game = Game()
    current_game.load_assets()

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN: # Détection du clic gauche
                if event.button == 1:
                    x, y = event.pos
                    current_game.click(x, y)

        tick = pygame.time.get_ticks()
        
        if current_game.health > 0:
            current_game.spawn_enemies(tick)
            current_game.fire(tick)
            current_game.enemy_move()
            current_game.draw(screen, tick)

        else:
            pygame.draw.rect(screen, BLACK, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
            screen.blit(pygame.font.SysFont("Arial", 80).render("Game Over", True, WHITE), (550, 400))
            pygame.display.flip()
            time.sleep(5)
            break

        pygame.display.flip()
        clock.tick(60)


    pygame.quit()

main()
