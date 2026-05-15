import pygame
import math
from constants import (
    PLAYER_COLOR, SWORD_COLOR, PLAYER_SPEED, PLAYER_MAX_HP, PLAYER_MAX_MP,
    PLAYER_ATK, PLAYER_DEF, ATTACK_RANGE, ATTACK_COOLDOWN, TILE_SIZE
)
from inventory import Inventory


class Player:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.w = 24
        self.h = 24
        self.speed = PLAYER_SPEED

        self.max_hp  = PLAYER_MAX_HP
        self.hp      = PLAYER_MAX_HP
        self.max_mp  = PLAYER_MAX_MP
        self.mp      = PLAYER_MAX_MP
        self.base_atk = PLAYER_ATK
        self.base_def = PLAYER_DEF
        self.atk_bonus = 0
        self.def_bonus = 0

        self.facing    = (1, 0)   # direction vector
        self.atk_timer = 0.0
        self.hit_timer = 0.0      # flash red when hit
        self.inv_timer = 0.0      # invincibility frames

        self.inventory = Inventory()
        self.alive = True

    @property
    def atk(self):
        return self.base_atk + self.atk_bonus

    @property
    def defense(self):
        return self.base_def + self.def_bonus

    def rect(self):
        return pygame.Rect(int(self.x) - self.w // 2, int(self.y) - self.h // 2, self.w, self.h)

    def attack_rect(self):
        """Hitbox in front of the player when swinging."""
        dx, dy = self.facing
        cx = int(self.x) + dx * (self.w // 2 + ATTACK_RANGE // 2)
        cy = int(self.y) + dy * (self.h // 2 + ATTACK_RANGE // 2)
        return pygame.Rect(cx - 14, cy - 14, 28, 28)

    def is_attacking(self):
        return self.atk_timer > ATTACK_COOLDOWN * 0.6

    def take_damage(self, amount):
        if self.inv_timer > 0:
            return
        dmg = max(1, amount - self.defense)
        self.hp -= dmg
        self.hit_timer = 0.25
        self.inv_timer = 0.6
        if self.hp <= 0:
            self.hp    = 0
            self.alive = False

    def update(self, dt, world):
        keys = pygame.key.get_pressed()

        # Movement
        dx = dy = 0
        if keys[pygame.K_LEFT]  or keys[pygame.K_a]: dx -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx += 1
        if keys[pygame.K_UP]    or keys[pygame.K_w]: dy -= 1
        if keys[pygame.K_DOWN]  or keys[pygame.K_s]: dy += 1

        if dx != 0 or dy != 0:
            length = math.hypot(dx, dy)
            dx /= length
            dy /= length
            self.facing = (dx, dy)

        # Slide collision: try X then Y separately
        new_x = self.x + dx * self.speed * dt
        test_rect = pygame.Rect(int(new_x) - self.w // 2, int(self.y) - self.h // 2, self.w, self.h)
        if not world.rect_collides(test_rect):
            self.x = new_x

        new_y = self.y + dy * self.speed * dt
        test_rect = pygame.Rect(int(self.x) - self.w // 2, int(new_y) - self.h // 2, self.w, self.h)
        if not world.rect_collides(test_rect):
            self.y = new_y

        # Timers
        if self.atk_timer > 0:
            self.atk_timer  = max(0, self.atk_timer  - dt)
        if self.hit_timer > 0:
            self.hit_timer  = max(0, self.hit_timer  - dt)
        if self.inv_timer > 0:
            self.inv_timer  = max(0, self.inv_timer  - dt)

    def start_attack(self):
        if self.atk_timer == 0:
            self.atk_timer = ATTACK_COOLDOWN

    def draw(self, surface, camera):
        cx = int(self.x) - camera.x
        cy = int(self.y) - camera.y
        hw = self.w // 2
        hh = self.h // 2

        color = (220, 80, 80) if self.hit_timer > 0 else PLAYER_COLOR
        pygame.draw.rect(surface, color, (cx - hw, cy - hh, self.w, self.h))

        # Eyes showing facing direction
        pygame.draw.circle(surface, (255, 255, 255), (cx - 4, cy - 4), 4)
        pygame.draw.circle(surface, (255, 255, 255), (cx + 4, cy - 4), 4)
        fx, fy = self.facing
        pygame.draw.circle(surface, (30, 30, 30), (cx - 4 + int(fx * 2), cy - 4 + int(fy * 2)), 2)
        pygame.draw.circle(surface, (30, 30, 30), (cx + 4 + int(fx * 2), cy - 4 + int(fy * 2)), 2)

        # Sword swing arc
        if self.is_attacking():
            ax = cx + int(self.facing[0]) * (hw + 10)
            ay = cy + int(self.facing[1]) * (hh + 10)
            pygame.draw.rect(surface, SWORD_COLOR, (ax - 5, ay - 5, 10, 10))
            pygame.draw.line(surface, SWORD_COLOR,
                             (cx + int(self.facing[0]) * hw, cy + int(self.facing[1]) * hh),
                             (ax, ay), 3)
