SCREEN_W = 800
SCREEN_H = 600
TILE_SIZE = 32
FPS = 60

# Colors
BLACK       = (0,   0,   0)
WHITE       = (255, 255, 255)
GRASS       = (60,  120, 40)
WATER       = (30,  80,  180)
WALL        = (80,  60,  50)
SAND        = (200, 180, 120)
PATH        = (150, 130, 90)

PLAYER_COLOR    = (50,  100, 220)
SWORD_COLOR     = (200, 200, 200)
ENEMY_COLOR     = (200, 50,  50)
ENEMY_ALERT     = (220, 100, 30)

HP_BAR_BG   = (80,  20,  20)
HP_BAR_FG   = (220, 50,  50)
MP_BAR_BG   = (20,  20,  80)
MP_BAR_FG   = (50,  80,  220)

ITEM_COLORS = {
    "health_potion": (220, 50,  50),
    "mana_potion":   (50,  80,  220),
    "sword":         (190, 190, 190),
    "shield":        (90,  140, 200),
    "gold":          (220, 180, 30),
    "key":           (210, 170, 40),
}

# Map tile IDs
T_GRASS = 0
T_WALL  = 1
T_WATER = 2
T_SAND  = 3
T_PATH  = 4

TILE_COLORS = {
    T_GRASS: GRASS,
    T_WALL:  WALL,
    T_WATER: WATER,
    T_SAND:  SAND,
    T_PATH:  PATH,
}

TILE_SOLID = {
    T_GRASS: False,
    T_WALL:  True,
    T_WATER: True,
    T_SAND:  False,
    T_PATH:  False,
}

# Player stats
PLAYER_SPEED    = 120   # px/s
PLAYER_MAX_HP   = 100
PLAYER_MAX_MP   = 60
PLAYER_ATK      = 18
PLAYER_DEF      = 5
ATTACK_RANGE    = 48
ATTACK_COOLDOWN = 0.45  # seconds

# Enemy stats
ENEMY_SPEED         = 70
ENEMY_CHASE_RANGE   = 180
ENEMY_ATTACK_RANGE  = 28
ENEMY_ATTACK_CD     = 1.2
ENEMY_DAMAGE        = 10

# Inventory
INV_SIZE = 8
