import math
from config import *
from defense import *
from enemy import *

class Game:

    def __init__(self):
        self.money = MONEY
        self.health = DESTINATION_HEALTH
        self.attack_team = ATTACK_TEAM
        self.defend_team = DEFEND_TEAM
        self.selected_defense = (None, 0)
        self.last_spawn_tick = 0
        self.list_available_turret = [Gatling(0, 0, None, None, None, None), Gatling(0, 0, None, None, None, None), Canon(0, 0, None, None, None, None), Laser(0, 0, None, None, None, None), Egun(0, 0, None, None, None, None)]
        self.tooltip = (False, 0, 0)

    def load_assets(self):
        self.textures = {}
        self.sounds = {}

        self.textures["grotte"] = pygame.image.load(DESTINATION_ICON).convert_alpha()
        self.textures["money"] = pygame.image.load(MONEY_ICON).convert_alpha()
        self.textures["money_32"] = pygame.image.load(MONEY_ICON_32).convert_alpha()
        self.textures["money_24"] = pygame.image.load(MONEY_ICON_24).convert_alpha()
        self.textures["money_16"] = pygame.image.load(MONEY_ICON_16).convert_alpha()
        self.textures["clock"] = pygame.image.load(CLOCK_ICON).convert_alpha()

        self.textures["snow"] = pygame.image.load(FLOOR_SNOW).convert_alpha()

        self.textures["item_place_tooltip"] = pygame.image.load(ITEM_PLACE_TOOLTIP).convert_alpha()
        self.textures["sell_button"] = pygame.image.load(SELL_BUTTON_ICON).convert_alpha()

        self.textures["item_place_co"] = pygame.image.load(ITEM_PLACE_CO).convert_alpha()
        self.textures["item_place_selected_co"] = pygame.image.load(ITEM_PLACE_SELECTED_CO).convert_alpha()

        self.textures["item_place_un"] = pygame.image.load(ITEM_PLACE_UN).convert_alpha()
        self.textures["item_place_selected_un"] = pygame.image.load(ITEM_PLACE_SELECTED_UN).convert_alpha()

        self.textures["item_place_ra"] = pygame.image.load(ITEM_PLACE_RA).convert_alpha()
        self.textures["item_place_selected_ra"] = pygame.image.load(ITEM_PLACE_SELECTED_RA).convert_alpha()

        self.textures["item_place_ep"] = pygame.image.load(ITEM_PLACE_EP).convert_alpha()
        self.textures["item_place_selected_ep"] = pygame.image.load(ITEM_PLACE_SELECTED_EP).convert_alpha()

        self.textures["item_place_le"] = pygame.image.load(ITEM_PLACE_LE).convert_alpha()
        self.textures["item_place_selected_le"] = pygame.image.load(ITEM_PLACE_SELECTED_LE).convert_alpha()

        self.textures["item_place_my"] = pygame.image.load(ITEM_PLACE_MY).convert_alpha()
        self.textures["item_place_selected_my"] = pygame.image.load(ITEM_PLACE_SELECTED_MY).convert_alpha()

        self.textures["punch"] = pygame.image.load(PUNCH_ICON).convert_alpha()
        self.textures["cooldown"] = pygame.image.load(COOLDOWN_ICON).convert_alpha()
        self.textures["range"] = pygame.image.load(RANGE_ICON).convert_alpha()
        self.textures["damage"] = pygame.image.load(DAMAGE_ICON).convert_alpha()

        self.textures["gat_base"] = pygame.image.load(GATLING_BASE).convert_alpha()
        self.textures["gat_turret"] = pygame.image.load(GATLING_TURRET).convert_alpha()
        self.textures["gat_turret_firing"] = pygame.image.load(GATLING_FIRING).convert_alpha()
        self.textures["gat_turret_45"] = pygame.image.load(GATLING_TURRET_45).convert_alpha()
        self.textures["gat_turret_blue_45"] = pygame.image.load(GATLING_TURRET_BLUE_45).convert_alpha()
        self.textures["gat_turret_yellow_45"] = pygame.image.load(GATLING_TURRET_YELLOW_45).convert_alpha()
        self.textures["gat_turret_red_45"] = pygame.image.load(GATLING_TURRET_RED_45).convert_alpha()
        self.sounds["gatling"] = pygame.mixer.Sound("ressources/gatling-firing-sound.wav")
        self.sounds["gatling"].set_volume(SOUND_EFFECT_VOLUME)

        self.textures["can_base"] = pygame.image.load(CANON_BASE).convert_alpha()
        self.textures["can_turret"] = pygame.image.load(CANON_TURRET).convert_alpha()
        self.textures["can_turret_firing"] = pygame.image.load(CANON_FIRING).convert_alpha()
        self.textures["can_turret_45"] = pygame.image.load(CANON_TURRET_45).convert_alpha()
        self.textures["can_turret_blue_45"] = pygame.image.load(CANON_TURRET_BLUE_45).convert_alpha()
        self.textures["can_turret_yellow_45"] = pygame.image.load(CANON_TURRET_YELLOW_45).convert_alpha()
        self.textures["can_turret_red_45"] = pygame.image.load(CANON_TURRET_RED_45).convert_alpha()
        self.sounds["canon"] = pygame.mixer.Sound("ressources/canon-firing-sound.wav")
        self.sounds["canon"].set_volume(SOUND_EFFECT_VOLUME)

        self.textures["las_base"] = pygame.image.load(LASER_BASE).convert_alpha()
        self.textures["las_turret"] = pygame.image.load(LASER_TURRET).convert_alpha()
        self.textures["las_turret_firing"] = pygame.image.load(LASER_FIRING).convert_alpha()
        self.textures["las_turret_45"] = pygame.image.load(LASER_TURRET_45).convert_alpha()
        self.textures["las_turret_blue_45"] = pygame.image.load(LASER_TURRET_BLUE_45).convert_alpha()
        self.textures["las_turret_yellow_45"] = pygame.image.load(LASER_TURRET_YELLOW_45).convert_alpha()
        self.textures["las_turret_red_45"] = pygame.image.load(LASER_TURRET_RED_45).convert_alpha()
        self.sounds["laser"] = pygame.mixer.Sound("ressources/laser-firing-sound.wav")
        self.sounds["laser"].set_volume(SOUND_EFFECT_VOLUME)

        self.textures["egu_base"] = pygame.image.load(EGUN_BASE).convert_alpha()
        self.textures["egu_turret"] = pygame.image.load(EGUN_TURRET).convert_alpha()
        self.textures["egu_turret_firing"] = pygame.image.load(EGUN_FIRING).convert_alpha()
        self.textures["egu_turret_45"] = pygame.image.load(EGUN_TURRET_45).convert_alpha()
        self.textures["egu_turret_blue_45"] = pygame.image.load(EGUN_TURRET_BLUE_45).convert_alpha()
        self.textures["egu_turret_yellow_45"] = pygame.image.load(EGUN_TURRET_YELLOW_45).convert_alpha()
        self.textures["egu_turret_red_45"] = pygame.image.load(EGUN_TURRET_RED_45).convert_alpha()
        self.sounds["egun"] = pygame.mixer.Sound("ressources/egun-firing-sound.wav")
        self.sounds["egun"].set_volume(SOUND_EFFECT_VOLUME)

        self.textures["goblin"] = pygame.image.load(GOBLIN_ICON).convert_alpha()
        self.textures["lemmming"] = pygame.image.load(LEMMING_ICON).convert_alpha()
        self.textures["blob"] = pygame.image.load(BLOB_ICON).convert_alpha()
    
    def click(self, x, y):
        
        if self.tooltip[0]:
            turret_coord = (self.tooltip[1], self.tooltip[2])
            click_rect = pygame.rect.Rect(x - 2, y - 2, 4, 4)
            choice = None
            upgrade_price = self.tooltip[3].upgrade_price
            if click_rect.colliderect((self.tooltip[1] - 80, self.tooltip[2] - 80, 64, 64)):
                choice = "blue"
            elif click_rect.colliderect((self.tooltip[1], self.tooltip[2] - 80, 64, 64)):
                choice = "yellow"
            elif click_rect.colliderect((self.tooltip[1] + 80, self.tooltip[2] - 80, 64, 64)):
                choice = "red"
            elif click_rect.colliderect((self.tooltip[1] + 16, self.tooltip[2] + 128, 32, 16)):
                choice = "sell"

            if choice != None:
                rank_order = ["co", "un", "ra", "ep", "le", "my"]
                if self.money >= upgrade_price:
                    match choice:
                        case "blue":
                            self.tooltip[3].cooldown -= self.tooltip[3].cooldown * 1/4
                        case "yellow":
                            self.tooltip[3].range += self.tooltip[3].range * 1/4
                        case "red":
                            self.tooltip[3].damage += self.tooltip[3].damage * 1/4
                        case "sell":
                            self.defend_team.remove(self.tooltip[3])
                            self.money += self.tooltip[3].sell_price
                            self.tooltip = (False, x, y, None)
                            return
                    
                    if self.tooltip[3].rarity != "my":
                        self.tooltip[3].rarity = rank_order[rank_order.index(self.tooltip[3].rarity) + 1]
                    self.money -= upgrade_price
                    return


        x, y = (x // CELL_SIZE) * CELL_SIZE, (y // CELL_SIZE) * CELL_SIZE

        match (x, y):
            case (0, 192):
                self.selected_defense = (None, y)
                return
            case (0, 256):
                self.selected_defense = ("gatling", y)
                return
            case (0, 320):
                self.selected_defense = ("canon", y)
                return
            case (0, 384):
                self.selected_defense = ("laser", y)
                return
            case (0, 448):
                self.selected_defense = ("egun", y)
                return
        
        for turret in self.defend_team:
            if turret == (x, y):
                if self.tooltip[0]:
                    self.tooltip = (False, x, y, None)
                else:
                    self.tooltip = (True, x, y, turret)
                return

        match self.selected_defense[0]:
            case None:
                click_rect = pygame.rect.Rect(x, y, 64, 64)

                for element in self.attack_team:
                    element_rect = element.image.get_rect(topleft=(element.x, element.y))

                    if element_rect.colliderect(click_rect):
                        if element.health <= PUNCH_DAMAGE:
                            self.attack_team.remove(element)
                            self.money += element.reward
                        element.health -= PUNCH_DAMAGE
                        return

            case "gatling":
                if self.money >= GAT_PRICE:
                    self.defend_team.append(Gatling(x, y, self.textures["gat_turret"], self.textures["gat_base"], self.textures["gat_turret_firing"], self.sounds["gatling"]))
                    self.money -= GAT_PRICE

            case "canon":
                if self.money >= CAN_PRICE:
                    self.defend_team.append(Canon(x, y, self.textures["can_turret"], self.textures["can_base"], self.textures["can_turret_firing"], self.sounds["canon"]))
                    self.money -= CAN_PRICE
            
            case "laser":
                if self.money >= LAS_PRICE:
                    self.defend_team.append(Laser(x, y, self.textures["las_turret"], self.textures["las_base"], self.textures["las_turret_firing"], self.sounds["laser"]))
                    self.money -= LAS_PRICE
            
            case "egun":
                if self.money >= EGU_PRICE:
                    self.defend_team.append(Egun(x, y, self.textures["egu_turret"], self.textures["egu_base"], self.textures["egu_turret_firing"], self.sounds["egun"]))
                    self.money -= EGU_PRICE


    
    def draw(self, screen, now):

        screen.fill(DARK_GREEN)
        # for x in range(0, SCREEN_WIDTH, CELL_SIZE):                          # Affichage de la grille
        #     pygame.draw.line(screen, GRAY, (x, 0), (x, SCREEN_HEIGHT))
        # for y in range(0, SCREEN_HEIGHT, CELL_SIZE):
        #     pygame.draw.line(screen, GRAY, (0, y), (SCREEN_WIDTH, y))

        # === Affichage du sol ===
        """ for col in range(0, SCREEN_WIDTH, CELL_SIZE):
            for row in range(0, SCREEN_HEIGHT, CELL_SIZE):
                screen.blit(self.textures[FLOOR_TYPE], (col, row)) """

        # === Affichage du chemin ===
        tmp_coord = (START_COORDS[0], START_COORDS[1], "D")
        for coord, direction in PATH.items():
            if coord == START_COORDS:
                continue
            while (tmp_coord[0], tmp_coord[1]) != coord:
                pygame.draw.rect(screen, PATH_COLOR, (tmp_coord[0], tmp_coord[1], 64, 64))
                match tmp_coord[2]:
                    case "D":
                        tmp_coord = (tmp_coord[0], tmp_coord[1] + 64, "D")
                    case "U":
                        tmp_coord = (tmp_coord[0], tmp_coord[1] - 64, "U")
                    case "R":
                        tmp_coord = (tmp_coord[0] + 64, tmp_coord[1], "R")
                    case "L":
                        tmp_coord = (tmp_coord[0] - 64, tmp_coord[1], "L")
                    case "F":
                        break
            tmp_coord = (coord[0], coord[1], direction)
            
        # === Affichage Menu gauche ===
        for i in range(192, 448 + 1, 64):
            item_place_name_menu = f"item_place_{self.list_available_turret[((i - 192) // 64)].rarity}"
            item_place_selected_name = f"item_place_selected_{self.list_available_turret[((i - 192) // 64)].rarity}"

            if self.selected_defense[1] == i:
                screen.blit(self.textures[item_place_selected_name], (0, i))
            else:
                screen.blit(self.textures[item_place_name_menu], (0, i))

        screen.blit(self.textures["punch"], (0, 192))

        screen.blit(self.textures["gat_base"], (0, 256))
        screen.blit(pygame.font.SysFont("Arial", 24).render(f"{GAT_PRICE}", True, WHITE), (96, 272))
        screen.blit(self.textures["money_32"], (64, 272))

        screen.blit(self.textures["can_base"], (0, 320))
        screen.blit(pygame.font.SysFont("Arial", 24).render(f"{CAN_PRICE}", True, WHITE), (96, 336))
        screen.blit(self.textures["money_32"], (64, 336))

        screen.blit(self.textures["las_base"], (0, 384))
        screen.blit(pygame.font.SysFont("Arial", 24).render(f"{LAS_PRICE}", True, WHITE), (96, 400))
        screen.blit(self.textures["money_32"], (64, 400))

        screen.blit(self.textures["egu_base"], (0, 448))
        screen.blit(pygame.font.SysFont("Arial", 24).render(f"{EGU_PRICE}", True, WHITE), (96, 464))
        screen.blit(self.textures["money_32"], (64, 464))

        screen.blit(self.textures["gat_turret_45"], (0, 256))
        screen.blit(self.textures["can_turret_45"], (0, 320))
        screen.blit(self.textures["las_turret_45"], (0, 384))
        screen.blit(self.textures["egu_turret_45"], (0, 448))
        
        # === Affichage des tourelles ===
        for element in self.defend_team:
            element.draw(screen, now)
        

        # === Affichage des enemie ===
        for element in self.attack_team:
                element.draw(screen)

        # === Affichage Argent ===
        screen.blit(pygame.font.SysFont("Arial", 48).render(f"{self.money}", True, WHITE), (64, 64)) # Affichage de l'argent possédé par le joueur
        screen.blit(self.textures["money"], (0, 64))


        # === Affichage Destination ===
        screen.blit(self.textures["grotte"], (DESTINATION_COORDS[0] - 32, DESTINATION_COORDS[1] - 32))
    
        ratio = self.health / DESTINATION_MAX_HEALTH

        pygame.draw.rect(screen, RED, (DESTINATION_COORDS[0] - 10 - 32, DESTINATION_COORDS[1] - 32, 148, 10))
        pygame.draw.rect(screen, GREEN, (DESTINATION_COORDS[0] - 10 - 32, DESTINATION_COORDS[1] - 32, ratio * 148, 10))
        pygame.draw.rect(screen, BLACK, (DESTINATION_COORDS[0] - 10 - 32, DESTINATION_COORDS[1] - 32, 148, 10), width=2)

        # === Affichage du Timer ===
        screen.blit(pygame.font.SysFont("Arial", 64).render(f"{(now // 1000) // 60:02}:{(now // 1000) % 60:02}", True, WHITE), (832, 0)) # Affichage de l'argent possédé par le joueur
        screen.blit(self.textures["clock"], (768, 16))

        # === Affichage du Tooltip ===
        if self.tooltip[0]:
            screen.blit(self.textures["item_place_tooltip"], (self.tooltip[1] - 96, self.tooltip[2] - 112))
            self.tooltip[3].draw_range(screen)
            match self.tooltip[3].rarity:
                case "co":
                    image_item_place = self.textures["item_place_un"]
                case "un":
                    image_item_place = self.textures["item_place_ra"]
                case "ra":
                    image_item_place = self.textures["item_place_ep"]
                case "ep":
                    image_item_place = self.textures["item_place_le"]
                case "le":
                    image_item_place = self.textures["item_place_my"]
                case "my":
                    image_item_place = self.textures["item_place_my"]
            
            match self.tooltip[3].type:
                case "gatling":
                    preview_price = f"{GAT_UPGRADE_PRICE}"
                    image_defense_preview = [self.textures["gat_turret_blue_45"], self.textures["gat_turret_yellow_45"], self.textures["gat_turret_red_45"]]
                case "canon":
                    preview_price = f"{CAN_UPGRADE_PRICE}"
                    image_defense_preview = [self.textures["can_turret_blue_45"], self.textures["can_turret_yellow_45"], self.textures["can_turret_red_45"]]
                case "laser":
                    preview_price = f"{LAS_UPGRADE_PRICE}"
                    image_defense_preview = [self.textures["las_turret_blue_45"], self.textures["las_turret_yellow_45"], self.textures["las_turret_red_45"]]
                case "egun":
                    preview_price = f"{EGU_UPGRADE_PRICE}"
                    image_defense_preview = [self.textures["egu_turret_blue_45"], self.textures["egu_turret_yellow_45"], self.textures["egu_turret_red_45"]]

            for i in range(self.tooltip[1] - 80, self.tooltip[1] + 80 + 1, 80):
                screen.blit(image_item_place, (i, self.tooltip[2] - 80))
                screen.blit(self.textures["gat_base"], (i, self.tooltip[2] - 80))
                screen.blit(image_defense_preview[((i - self.tooltip[1]) // 80) + 1], (i, self.tooltip[2] - 80))
                screen.blit(pygame.font.SysFont("Arial", 22).render(preview_price, True, WHITE), (i + 24, self.tooltip[2] - 104))
                screen.blit(self.textures["money_24"], (i, self.tooltip[2] - 104))
            
            image_stats_tooltip = f"item_place_{self.tooltip[3].rarity}"
            screen.blit(self.textures[image_stats_tooltip], (self.tooltip[1], self.tooltip[2] + 64))
            screen.blit(self.textures["sell_button"], (self.tooltip[1] + 16, self.tooltip[2] + 128))

            screen.blit(pygame.font.SysFont("Arial", 16).render(f"{self.tooltip[3].cooldown / 1000:.2f}", True, BLACK), (self.tooltip[1] + 24, self.tooltip[2] + 72))
            screen.blit(self.textures["cooldown"], (self.tooltip[1] + 10, self.tooltip[2] + 72))
            screen.blit(pygame.font.SysFont("Arial", 16).render(f"{self.tooltip[3].range:.2f}", True, BLACK), (self.tooltip[1] + 24, self.tooltip[2] + 88))
            screen.blit(self.textures["range"], (self.tooltip[1] + 10, self.tooltip[2] + 88))
            screen.blit(pygame.font.SysFont("Arial", 16).render(f"{self.tooltip[3].damage:.2f}", True, BLACK), (self.tooltip[1] + 24, self.tooltip[2] + 104))
            screen.blit(self.textures["damage"], (self.tooltip[1] + 10, self.tooltip[2] + 104))

    def spawn_enemies(self, tick):

        if tick <= 60000:
            if abs(tick - self.last_spawn_tick) > 5000:
                self.attack_team.append(Blob(self.textures["blob"], 20))
                self.last_spawn_tick = tick
        elif tick <= 180000:
            if abs(tick - self.last_spawn_tick) > 2000:
                self.attack_team.append(Blob(self.textures["blob"], 30))
                self.last_spawn_tick = tick
        elif tick <= 300000:
            if abs(tick - self.last_spawn_tick) > 1500:
                self.attack_team.append(Goblin(self.textures["goblin"], 50))
                self.last_spawn_tick = tick
    
    def fire(self, tick):

        for element in self.defend_team:
            self.money = element.fire(self.attack_team, tick, self.money)
    
    def enemy_move(self):

        destination_rect = self.textures["grotte"].get_rect(topleft=(DESTINATION_COORDS[0], DESTINATION_COORDS[1]))

        index_to_remove = []
        for element in range(len(self.attack_team) - 1, -1, -1):
            element_rect = self.attack_team[element].image.get_rect(topleft=(self.attack_team[element].x, self.attack_team[element].y))

            if element_rect.colliderect(destination_rect) and self.attack_team[element].health > 0:
                index_to_remove.append(element)
                self.health -= self.attack_team[element].health
                self.money += self.attack_team[element].health / 2
            else:
                self.attack_team[element].move()
        
        for i in index_to_remove:
            self.attack_team.pop(i)
