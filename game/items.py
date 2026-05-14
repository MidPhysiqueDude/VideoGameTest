from constants import ITEM_COLORS

class Item:
    def __init__(self, name, kind, value, x=0, y=0):
        self.name  = name
        self.kind  = kind   # "consumable" | "weapon" | "armor" | "misc"
        self.value = value  # hp_restore, atk_bonus, def_bonus, or gold amount
        self.x     = float(x)
        self.y     = float(y)
        self.collected = False
        self.color = ITEM_COLORS.get(name, (200, 200, 50))
        self.size  = 14

    def world_rect(self):
        import pygame
        half = self.size // 2
        return pygame.Rect(int(self.x) - half, int(self.y) - half, self.size, self.size)

    def draw(self, surface, camera):
        import pygame
        if self.collected:
            return
        cx = int(self.x) - camera.x
        cy = int(self.y) - camera.y
        half = self.size // 2
        pygame.draw.rect(surface, self.color, (cx - half, cy - half, self.size, self.size))
        pygame.draw.rect(surface, (255, 255, 255), (cx - half, cy - half, self.size, self.size), 1)


ITEM_DEFS = {
    "health_potion": lambda x, y: Item("health_potion", "consumable", 30, x, y),
    "mana_potion":   lambda x, y: Item("mana_potion",   "consumable", 20, x, y),
    "sword":         lambda x, y: Item("sword",         "weapon",     12, x, y),
    "shield":        lambda x, y: Item("shield",        "armor",      8,  x, y),
    "gold":          lambda x, y: Item("gold",          "misc",       10, x, y),
    "key":           lambda x, y: Item("key",           "misc",       1,  x, y),
}


def make_item(name, x, y):
    factory = ITEM_DEFS.get(name)
    if factory:
        return factory(x, y)
    return Item(name, "misc", 0, x, y)
