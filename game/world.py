import pygame
from constants import TILE_SIZE, TILE_COLORS, TILE_SOLID, T_GRASS, T_WALL, T_WATER, T_SAND, T_PATH

# fmt: off
MAP_DATA = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,1],
    [1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1],
    [1,0,0,0,0,0,4,4,4,4,4,4,4,4,4,4,4,0,0,0,1,0,0,0,1],
    [1,0,0,0,0,0,4,2,2,2,2,2,2,2,2,2,4,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,4,2,2,2,2,2,2,2,2,2,4,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,4,2,2,2,2,2,2,2,2,2,4,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,4,2,2,2,2,2,2,2,2,2,4,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,4,2,2,2,2,2,2,2,2,2,4,0,0,0,1,1,0,0,1],
    [1,0,0,0,0,0,4,4,4,4,4,4,4,4,4,4,4,0,0,0,1,0,0,0,1],
    [1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1],
    [1,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,3,3,3,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,3,3,3,3,3,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,3,3,3,3,3,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,3,3,3,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]
# fmt: on

MAP_ROWS = len(MAP_DATA)
MAP_COLS = len(MAP_DATA[0])
MAP_PX_W = MAP_COLS * TILE_SIZE
MAP_PX_H = MAP_ROWS * TILE_SIZE


class World:
    def __init__(self):
        self.tiles = MAP_DATA
        self._tile_surfaces = {}
        for tid, color in TILE_COLORS.items():
            surf = pygame.Surface((TILE_SIZE, TILE_SIZE))
            surf.fill(color)
            if tid == 2:  # water shimmer border
                pygame.draw.rect(surf, (60, 110, 200), surf.get_rect(), 1)
            elif tid == 1:  # wall bevel
                pygame.draw.rect(surf, (110, 90, 70), surf.get_rect(), 2)
            self._tile_surfaces[tid] = surf

    def is_solid(self, tile_x, tile_y):
        if tile_x < 0 or tile_y < 0 or tile_x >= MAP_COLS or tile_y >= MAP_ROWS:
            return True
        return TILE_SOLID.get(self.tiles[tile_y][tile_x], False)

    def rect_collides(self, rect):
        """Return True if the given pixel rect overlaps any solid tile."""
        left   = rect.left   // TILE_SIZE
        right  = (rect.right  - 1) // TILE_SIZE
        top    = rect.top    // TILE_SIZE
        bottom = (rect.bottom - 1) // TILE_SIZE
        for ty in range(top, bottom + 1):
            for tx in range(left, right + 1):
                if self.is_solid(tx, ty):
                    return True
        return False

    def draw(self, surface, camera):
        # Only draw visible tiles
        start_x = max(0, camera.x // TILE_SIZE)
        start_y = max(0, camera.y // TILE_SIZE)
        end_x   = min(MAP_COLS, (camera.x + surface.get_width())  // TILE_SIZE + 1)
        end_y   = min(MAP_ROWS, (camera.y + surface.get_height()) // TILE_SIZE + 1)

        for ty in range(start_y, end_y):
            for tx in range(start_x, end_x):
                tid = self.tiles[ty][tx]
                surf = self._tile_surfaces.get(tid, self._tile_surfaces[T_GRASS])
                surface.blit(surf, (tx * TILE_SIZE - camera.x, ty * TILE_SIZE - camera.y))
