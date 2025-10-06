import os

# Valeurs de config
SCREEN_WIDTH = 1664
SCREEN_HEIGHT = 1024
CELL_SIZE = 64
START_COORDS = (320, 0)
DESTINATION_HEALTH = 100
DESTINATION_MAX_HEALTH = 100
DESTINATION_COORDS = (320, 832)
PATH = {(START_COORDS[0], START_COORDS[1]): "D", (320, 448): "R", (1280, 448): "U", (1280, 128): "L", (1024, 128): "D", (1024, 832): "L", (DESTINATION_COORDS[0], DESTINATION_COORDS[1]): "F"}
MONEY = 500
PUNCH_DAMAGE = 1
SOUND_EFFECT_VOLUME = 0.1
FLOOR_TYPE = "snow"

# Gatling
GAT_RANGE = 200
GAT_DAMAGE = 2
GAT_COOLDOWN = 300
GAT_ROTATE_SPEED = 10
GAT_PRICE = 30
GAT_SELL_PRICE = 10
GAT_UPGRADE_PRICE = 15

# Canon
CAN_RANGE = 500
CAN_DAMAGE = 15
CAN_COOLDOWN = 1000
CAN_ROTATE_SPEED = 1
CAN_PRICE = 60
CAN_SELL_PRICE = 20
CAN_UPGRADE_PRICE = 30


# Laser
LAS_RANGE = 250
LAS_DAMAGE = 50
LAS_COOLDOWN = 5000
LAS_ROTATE_SPEED = 5
LAS_PRICE = 100
LAS_SELL_PRICE = 30
LAS_UPGRADE_PRICE = 50


# Egun
EGU_RANGE = 350
EGU_DAMAGE = 20
EGU_COOLDOWN = 2000
EGU_ROTATE_SPEED = 6
EGU_PRICE = 250
EGU_SELL_PRICE = 50
EGU_UPGRADE_PRICE = 120

# Goblin
GOBLIN_HEALTH = 150
GOBLIN_SPEED = 1.5

# Lemming
LEMMING_HEALTH = 25
LEMMING_SPEED = 2

# Blob
BLOB_HEALTH = 50
BLOB_SPEED = 3











# Couleurs
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
DARK_GREEN = (0, 96, 0)
PATH_COLOR = (180, 120, 0)

# Valeurs de lancement (à ne pas toucher)
ATTACK_TEAM = []
DEFEND_TEAM = []


# Image pré-chargé
MONEY_ICON = os.path.join("ressources", "coin.png")
MONEY_ICON_32 = os.path.join("ressources", "coin-32.png")
MONEY_ICON_24 = os.path.join("ressources", "coin-24.png")
MONEY_ICON_16 = os.path.join("ressources", "coin-16.png")
CLOCK_ICON = os.path.join("ressources", "horloge.png")
DESTINATION_ICON = os.path.join("ressources", "grotte_3.png")

FLOOR_SNOW = os.path.join("ressources", "snow.png")

ITEM_PLACE_TOOLTIP = os.path.join("ressources", "item-place-tooltip.png")
SELL_BUTTON_ICON = os.path.join("ressources", "sell-button.png")

ITEM_PLACE_CO = os.path.join("ressources", "item-place-co.png")
ITEM_PLACE_SELECTED_CO = os.path.join("ressources", "item-place-co-selected.png")

ITEM_PLACE_UN = os.path.join("ressources", "item-place-un.png")
ITEM_PLACE_SELECTED_UN = os.path.join("ressources", "item-place-un-selected.png")

ITEM_PLACE_RA = os.path.join("ressources", "item-place-ra.png")
ITEM_PLACE_SELECTED_RA = os.path.join("ressources", "item-place-ra-selected.png")

ITEM_PLACE_EP = os.path.join("ressources", "item-place-ep.png")
ITEM_PLACE_SELECTED_EP = os.path.join("ressources", "item-place-ep-selected.png")

ITEM_PLACE_LE = os.path.join("ressources", "item-place-le.png")
ITEM_PLACE_SELECTED_LE = os.path.join("ressources", "item-place-le-selected.png")

ITEM_PLACE_MY = os.path.join("ressources", "item-place-my.png")
ITEM_PLACE_SELECTED_MY = os.path.join("ressources", "item-place-my-selected.png")

PUNCH_ICON = os.path.join("ressources", "punch.png")
COOLDOWN_ICON = os.path.join("ressources", "cooldown.png")
RANGE_ICON = os.path.join("ressources", "range.png")
DAMAGE_ICON = os.path.join("ressources", "damage.png")

GATLING_TURRET = os.path.join("ressources", "gatling-top.png")
GATLING_TURRET_45 = os.path.join("ressources", "gatling-top-45.png")
GATLING_TURRET_BLUE_45 = os.path.join("ressources", "gatling-top-blue-45.png")
GATLING_TURRET_YELLOW_45 = os.path.join("ressources", "gatling-top-yellow-45.png")
GATLING_TURRET_RED_45 = os.path.join("ressources", "gatling-top-red-45.png")
GATLING_BASE = os.path.join("ressources", "base.png")
GATLING_FIRING = os.path.join("ressources", "gatling-firing.png")

CANON_TURRET = os.path.join("ressources", "canon-top.png")
CANON_TURRET_45 = os.path.join("ressources", "canon-top-45.png")
CANON_TURRET_BLUE_45 = os.path.join("ressources", "canon-top-blue-45.png")
CANON_TURRET_YELLOW_45 = os.path.join("ressources", "canon-top-yellow-45.png")
CANON_TURRET_RED_45 = os.path.join("ressources", "canon-top-red-45.png")
CANON_BASE = os.path.join("ressources", "base.png")
CANON_FIRING = os.path.join("ressources", "canon-firing.png")

LASER_TURRET = os.path.join("ressources", "laser-top.png")
LASER_TURRET_45 = os.path.join("ressources", "laser-top-45.png")
LASER_TURRET_BLUE_45 = os.path.join("ressources", "laser-top-blue-45.png")
LASER_TURRET_YELLOW_45 = os.path.join("ressources", "laser-top-yellow-45.png")
LASER_TURRET_RED_45 = os.path.join("ressources", "laser-top-red-45.png")
LASER_BASE = os.path.join("ressources", "base.png")
LASER_FIRING = os.path.join("ressources", "laser-top.png")

EGUN_TURRET = os.path.join("ressources", "egun-top.png")
EGUN_TURRET_45 = os.path.join("ressources", "egun-top-45.png")
EGUN_TURRET_BLUE_45 = os.path.join("ressources", "egun-top-blue-45.png")
EGUN_TURRET_YELLOW_45 = os.path.join("ressources", "egun-top-yellow-45.png")
EGUN_TURRET_RED_45 = os.path.join("ressources", "egun-top-red-45.png")
EGUN_BASE = os.path.join("ressources", "base.png")
EGUN_FIRING = os.path.join("ressources", "egun-firing.png")

GOBLIN_ICON = os.path.join("ressources", "Gobelin_1.png")
LEMMING_ICON = os.path.join("ressources", "lemming.png")
BLOB_ICON = os.path.join("ressources", "blob.png")
