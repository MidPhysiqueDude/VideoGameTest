from constants import INV_SIZE, WHITE, BLACK, ITEM_COLORS

class Inventory:
    def __init__(self):
        self.slots = [None] * INV_SIZE
        self.selected = 0
        self.gold = 0

    def add(self, item):
        for i, slot in enumerate(self.slots):
            if slot is None:
                self.slots[i] = item
                return True
        return False  # full

    def remove(self, index):
        item = self.slots[index]
        self.slots[index] = None
        return item

    def use(self, index, player):
        item = self.slots[index]
        if item is None:
            return False
        if item.kind == "consumable":
            if item.name == "health_potion":
                player.hp = min(player.max_hp, player.hp + item.value)
            elif item.name == "mana_potion":
                player.mp = min(player.max_mp, player.mp + item.value)
            self.slots[index] = None
            return True
        elif item.kind == "weapon":
            player.atk_bonus = item.value
            return False  # equipped, not consumed
        elif item.kind == "armor":
            player.def_bonus = item.value
            return False
        return False

    def select_next(self):
        self.selected = (self.selected + 1) % INV_SIZE

    def select_prev(self):
        self.selected = (self.selected - 1) % INV_SIZE

    def draw(self, surface):
        import pygame
        slot_size = 40
        padding   = 4
        start_x   = 10
        start_y   = surface.get_height() - slot_size - 10

        for i, item in enumerate(self.slots):
            x = start_x + i * (slot_size + padding)
            color = (50, 50, 50) if item is None else ITEM_COLORS.get(item.name, (150, 150, 150))
            border = (220, 200, 60) if i == self.selected else (120, 120, 120)

            pygame.draw.rect(surface, color,  (x, start_y, slot_size, slot_size))
            pygame.draw.rect(surface, border, (x, start_y, slot_size, slot_size), 2)

            if item:
                font = pygame.font.SysFont(None, 16)
                label = item.name.replace("_", " ").split()[0][:6]
                txt = font.render(label, True, WHITE)
                surface.blit(txt, (x + 2, start_y + slot_size - 14))

        # Selected item name
        sel = self.slots[self.selected]
        if sel:
            font = pygame.font.SysFont(None, 22)
            txt = font.render(f"[F] Use: {sel.name.replace('_',' ')}", True, (220, 220, 80))
            surface.blit(txt, (start_x, start_y - 20))

        # Gold counter
        font = pygame.font.SysFont(None, 22)
        txt = font.render(f"Gold: {self.gold}", True, (220, 180, 30))
        surface.blit(txt, (surface.get_width() - 90, surface.get_height() - 28))
