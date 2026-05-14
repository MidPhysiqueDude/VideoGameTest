import pygame
from constants import HP_BAR_BG, HP_BAR_FG, MP_BAR_BG, MP_BAR_FG, WHITE


def draw_bar(surface, x, y, w, h, value, maximum, bg, fg, label):
    font = pygame.font.SysFont(None, 18)
    pygame.draw.rect(surface, bg, (x, y, w, h))
    filled = int(w * (value / maximum)) if maximum > 0 else 0
    pygame.draw.rect(surface, fg, (x, y, filled, h))
    pygame.draw.rect(surface, (180, 180, 180), (x, y, w, h), 1)
    txt = font.render(f"{label}: {value}/{maximum}", True, WHITE)
    surface.blit(txt, (x + 2, y + 1))


class HUD:
    def __init__(self):
        self._font_big   = None
        self._font_small = None

    def _ensure_fonts(self):
        if self._font_big is None:
            self._font_big   = pygame.font.SysFont(None, 32)
            self._font_small = pygame.font.SysFont(None, 22)

    def draw(self, surface, player):
        self._ensure_fonts()

        # HP bar
        draw_bar(surface, 10, 10, 180, 18,
                 player.hp, player.max_hp, HP_BAR_BG, HP_BAR_FG, "HP")

        # MP bar
        draw_bar(surface, 10, 32, 180, 18,
                 player.mp, player.max_mp, MP_BAR_BG, MP_BAR_FG, "MP")

        # ATK / DEF stats
        stat_txt = self._font_small.render(
            f"ATK {player.atk}  DEF {player.defense}", True, (200, 200, 200)
        )
        surface.blit(stat_txt, (10, 54))

        # Controls hint (top-right)
        hints = [
            "WASD: Move",
            "Space: Attack",
            "E: Pick up",
            "F: Use item",
            "Q/R: Scroll inv",
        ]
        for i, hint in enumerate(hints):
            txt = self._font_small.render(hint, True, (160, 160, 160))
            surface.blit(txt, (surface.get_width() - 130, 10 + i * 18))

    def draw_death(self, surface):
        self._ensure_fonts()
        w, h = surface.get_size()
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surface.blit(overlay, (0, 0))
        txt  = self._font_big.render("YOU DIED", True, (220, 50, 50))
        txt2 = self._font_small.render("Press R to restart", True, (200, 200, 200))
        surface.blit(txt,  (w // 2 - txt.get_width()  // 2, h // 2 - 30))
        surface.blit(txt2, (w // 2 - txt2.get_width() // 2, h // 2 + 10))
