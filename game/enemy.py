import pygame
import math
import random
from constants import (
    ENEMY_COLOR, ENEMY_ALERT, ENEMY_SPEED, ENEMY_CHASE_RANGE,
    ENEMY_ATTACK_RANGE, ENEMY_ATTACK_CD, ENEMY_DAMAGE,
)


class Enemy:
    def __init__(self, x, y, hp=40):
        self.x = float(x)
        self.y = float(y)
        self.w = 22
        self.h = 22
        self.max_hp  = hp
        self.hp      = hp
        self.speed   = ENEMY_SPEED
        self.alive   = True

        self.state    = "wander"   # "wander" | "chase" | "attack"
        self.atk_timer = 0.0
        self.hit_timer = 0.0
        self.wander_timer = 0.0
        self.wander_dx = 0.0
        self.wander_dy = 0.0
        self._pick_wander_dir()

        # Loot: list of item names to drop
        self.loot = random.choice([
            ["health_potion"],
            ["gold"],
            ["gold", "gold"],
            [],
        ])

    def _pick_wander_dir(self):
        angle = random.uniform(0, 2 * math.pi)
        self.wander_dx = math.cos(angle)
        self.wander_dy = math.sin(angle)
        self.wander_timer = random.uniform(1.0, 3.0)

    def rect(self):
        return pygame.Rect(int(self.x) - self.w // 2, int(self.y) - self.h // 2, self.w, self.h)

    def dist_to_player(self, player):
        return math.hypot(player.x - self.x, player.y - self.y)

    def take_damage(self, amount):
        self.hp -= amount
        self.hit_timer = 0.2
        if self.hp <= 0:
            self.hp    = 0
            self.alive = False

    def update(self, dt, world, player):
        if self.hit_timer > 0:
            self.hit_timer = max(0, self.hit_timer - dt)
        if self.atk_timer > 0:
            self.atk_timer = max(0, self.atk_timer - dt)

        dist = self.dist_to_player(player)

        if dist < ENEMY_ATTACK_RANGE:
            self.state = "attack"
        elif dist < ENEMY_CHASE_RANGE:
            self.state = "chase"
        else:
            self.state = "wander"

        if self.state == "attack":
            if self.atk_timer == 0:
                player.take_damage(ENEMY_DAMAGE)
                self.atk_timer = ENEMY_ATTACK_CD

        elif self.state == "chase":
            dx = player.x - self.x
            dy = player.y - self.y
            length = math.hypot(dx, dy)
            if length > 0:
                dx /= length
                dy /= length
            self._move(dx, dy, dt, world)

        else:  # wander
            self.wander_timer -= dt
            if self.wander_timer <= 0:
                self._pick_wander_dir()
            self._move(self.wander_dx, self.wander_dy, dt * 0.4, world)

    def _move(self, dx, dy, dt, world):
        speed = self.speed

        new_x = self.x + dx * speed * dt
        test  = pygame.Rect(int(new_x) - self.w // 2, int(self.y) - self.h // 2, self.w, self.h)
        if not world.rect_collides(test):
            self.x = new_x
        else:
            self._pick_wander_dir()

        new_y = self.y + dy * speed * dt
        test  = pygame.Rect(int(self.x) - self.w // 2, int(new_y) - self.h // 2, self.w, self.h)
        if not world.rect_collides(test):
            self.y = new_y

    def draw(self, surface, camera):
        cx = int(self.x) - camera.x
        cy = int(self.y) - camera.y
        hw = self.w // 2
        hh = self.h // 2

        color = (230, 230, 50) if self.hit_timer > 0 else (
            ENEMY_ALERT if self.state in ("chase", "attack") else ENEMY_COLOR
        )
        pygame.draw.rect(surface, color, (cx - hw, cy - hh, self.w, self.h))

        # Horns
        pygame.draw.line(surface, (120, 20, 20), (cx - 6, cy - hh), (cx - 8, cy - hh - 8), 2)
        pygame.draw.line(surface, (120, 20, 20), (cx + 6, cy - hh), (cx + 8, cy - hh - 8), 2)

        # HP bar above
        bar_w = self.w
        bar_h = 4
        ratio = self.hp / self.max_hp
        pygame.draw.rect(surface, (80, 20, 20),  (cx - hw, cy - hh - 8, bar_w, bar_h))
        pygame.draw.rect(surface, (220, 50, 50), (cx - hw, cy - hh - 8, int(bar_w * ratio), bar_h))
