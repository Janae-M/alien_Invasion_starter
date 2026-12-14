import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet

class Alien(Sprite):
    def __init__(self, fleet: 'AlienFleet', x: float, y: float) -> None:
        super().__init__()

        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.image = self._facing_image()

        self.rect = self.image.get_rect()
        self.rect.x = int(x)
        self.rect.y = int(y)

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def _facing_image(self) -> pygame.Surface:
        if self.fleet.fleet_direction > 0:
            return self.fleet.image_right
        return self.fleet.image_left

    def update(self) -> None:
        temp_speed = self.settings.fleet_speed

        self.x += temp_speed * self.fleet.fleet_direction
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        self.image = self._facing_image()

    def check_edges(self) -> bool:
        if self.fleet.fleet_direction > 0:
            return self.rect.right >= self.boundaries.right
        return self.rect.left <= self.boundaries.left

    def draw_alien(self) -> None:
        self.screen.blit(self.image, self.rect)