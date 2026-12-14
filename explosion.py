import math
import random
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Explosion(Sprite):
    """custom fireball animation where an alien was destroyed."""
    
    _frame_cache: dict = {}

    def __init__(self,game: 'AlienInvasion', center: tuple) -> None:
        super().__init__()
        self.settings = game.settings
        self.frames = self._get_frames(self.settings.explosion_size,
            self.settings.explosion_frames)
        self.frame_index = 0
        self.frame_timer = 0

        self.image = self.frames[0]
        self.rect = self.image.get_rect(center=center)

    @classmethod
    def _get_frames(cls, size: int, count: int) -> list:
        key = (size, count)
        if key not in cls._frame_cache:
            cls._frame_cache[key] = cls._build_frames(size, count)
        return cls._frame_cache[key]

    @staticmethod
    def _build_frames(size: int, count: int) -> list:
        rng = random.Random(3)
        spark_angles = [rng.uniform(0, math.tau) for _ in range(9)]
        spark_lengths = [rng.uniform(0.8, 1.0) for _ in range(9)]
        center = (size // 2, size // 2)
        max_radius = size // 2
        frames = []

        for i in range(count):
            t = i / max(1, count - 1)
            fade = (1 - t) ** 0.8
            radius = max(2, int(max_radius * (0.25 + 0.75 * math.sqrt(t))))

            surface = pygame.Surface((size, size), pygame.SRCALPHA)

            pygame.draw.circle(surface, (220, 50, 20, int(150 * fade)), center, radius)
            pygame.draw.circle(surface, (255, 140, 30, int(200 * fade)), center,
                max(1, int(radius * 0.72)))
            pygame.draw.circle(surface, (255, 235, 170, int(255 * fade)), center,
                max(1, int(radius * 0.40 * (1 - t))))

            for angle, length in zip(spark_angles, spark_lengths):
                start = radius * 0.55
                end = min(max_radius - 1, radius * length * 1.15)
                p1 = (center[0] + math.cos(angle) * start, center[1] + math.sin(angle) * start)
                p2 = (center[0] + math.cos(angle) * end, center[1] + math.sin(angle) * end)
                pygame.draw.line(surface, (255, 215, 110, int(255 * fade)), p1, p2, 2)

            frames.append(surface)
        return frames

    def update(self) -> None:
        self.frame_timer += 1
        if self.frame_timer >= self.settings.explosion_frame_delay:
            self.frame_timer = 0
            self.frame_index += 1
            if self.frame_index >= len(self.frames):
                self.kill()
                return
            self.image = self.frames[self.frame_index]