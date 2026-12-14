import math
import random
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Explosion(Sprite):
    """custom fireball animation where an alien was destroyed."""

    def __init__(self,game: 'AlienInvasion', center: tuple) -> None:
        super().__init__()
        self.settings = game.settings
        self.frames = self._get_frames(self.settings.explosion_size,
            self.settings.explosion_frames)
        self.frame_index = 0
        self.frame_timer = 0