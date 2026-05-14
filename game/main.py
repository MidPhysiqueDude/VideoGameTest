import sys
import os
os.environ["SDL_VIDEODRIVER"] = os.environ.get("SDL_VIDEODRIVER", "x11")

import pygame

from constants import SCREEN_W, SCREEN_H, FPS, BLACK, TILE_SIZE
from world import World, MAP_PX_W, MAP_PX_H
from player import Player
from enemy import Enemy
from items import make_item
from hud import HUD


# ── Spawn configuration ──────────────────────────────────────────────────────

ENEMY_SPAWNS = [
    (5 * TILE_SIZE + 16, 2 * TILE_SIZE + 16),
    (20 * TILE_SIZE + 16, 3 * TILE_SIZE + 16),
    (18 * TILE_SIZE + 16, 8 * TILE_SIZE + 16),
    (6 * TILE_SIZE + 16, 14 * TILE_SIZE + 16),
    (13 * TILE_SIZE + 16, 15 * TILE_SIZE + 16),
    (22 * TILE_SIZE + 16, 13 * TILE_SIZE + 16),
]

ITEM_SPAWNS = [
    ("health_potion", 3  * TILE_SIZE + 16, 8  * TILE_SIZE + 16),
    ("health_potion", 22 * TILE_SIZE + 16, 10 * TILE_SIZE + 16),
    ("mana_potion",   10 * TILE_SIZE + 16, 2  * TILE_SIZE + 16),
    ("sword",         20 * TILE_SIZE + 16, 17 * TILE_SIZE + 16),
    ("shield",        2  * TILE_SIZE + 16, 17 * TILE_SIZE + 16),
    ("gold",          14 * TILE_SIZE + 16, 7  * TILE_SIZE + 16),
    ("gold",          8  * TILE_SIZE + 16, 16 * TILE_SIZE + 16),
    ("key",           22 * TILE_SIZE + 16, 17 * TILE_SIZE + 16),
]


# ── Camera ────────────────────────────────────────────────────────────────────

class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0

    def follow(self, target_x, target_y, screen_w, screen_h):
        self.x = int(target_x) - screen_w // 2
        self.y = int(target_y) - screen_h // 2
        self.x = max(0, min(self.x, MAP_PX_W - screen_w))
        self.y = max(0, min(self.y, MAP_PX_H - screen_h))


# ── Game state ────────────────────────────────────────────────────────────────

def build_state():
    world   = World()
    player  = Player(2 * TILE_SIZE + 16, 2 * TILE_SIZE + 16)
    enemies = [Enemy(ex, ey) for ex, ey in ENEMY_SPAWNS]
    items   = [make_item(name, ix, iy) for name, ix, iy in ITEM_SPAWNS]
    camera  = Camera()
    return world, player, enemies, items, camera


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("Dungeon Quest")
    clock = pygame.time.Clock()
    hud   = HUD()

    world, player, enemies, items, camera = build_state()

    while True:
        dt = clock.tick(FPS) / 1000.0

        # ── Events ──
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                # Attack
                if event.key == pygame.K_SPACE:
                    if player.alive:
                        player.start_attack()

                # Pick up nearest item
                if event.key == pygame.K_e and player.alive:
                    prect = player.rect()
                    pickup_range = prect.inflate(20, 20)
                    for item in items:
                        if not item.collected and pickup_range.colliderect(item.world_rect()):
                            if item.name == "gold":
                                player.inventory.gold += item.value
                                item.collected = True
                            elif player.inventory.add(item):
                                item.collected = True
                            break

                # Use selected inventory item
                if event.key == pygame.K_f and player.alive:
                    player.inventory.use(player.inventory.selected, player)

                # Scroll inventory
                if event.key == pygame.K_q and player.alive:
                    player.inventory.select_prev()
                if event.key == pygame.K_r and player.alive:
                    player.inventory.select_next()

                # Restart after death
                if event.key == pygame.K_r and not player.alive:
                    world, player, enemies, items, camera = build_state()

        # ── Update ──
        if player.alive:
            player.update(dt, world)

            # Check player attacks hitting enemies
            if player.is_attacking():
                arect = player.attack_rect()
                for enemy in enemies:
                    if enemy.alive and arect.colliderect(enemy.rect()):
                        enemy.take_damage(player.atk)

            # Update enemies; collect loot drops
            new_items = []
            for enemy in enemies:
                if enemy.alive:
                    enemy.update(dt, world, player)
                elif enemy.loot:
                    for loot_name in enemy.loot:
                        new_items.append(make_item(loot_name, enemy.x, enemy.y))
                    enemy.loot = []
            items.extend(new_items)

            enemies = [e for e in enemies if e.alive]
            camera.follow(player.x, player.y, SCREEN_W, SCREEN_H)

        # ── Draw ──
        screen.fill(BLACK)
        world.draw(screen, camera)

        for item in items:
            if not item.collected:
                item.draw(screen, camera)

        for enemy in enemies:
            enemy.draw(screen, camera)

        player.draw(screen, camera)

        hud.draw(screen, player)
        player.inventory.draw(screen)

        if not player.alive:
            hud.draw_death(screen)

        pygame.display.flip()


if __name__ == "__main__":
    main()
