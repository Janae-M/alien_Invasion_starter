import pygame
from alien import Alien
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class AlienFleet:

    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self._pattern_builders = {
            'wedge': self._wedge_cells,
            'cross': self._cross_cells,
        }
        self._load_images()
        self.create_fleet()

    def _load_images(self) -> None:
        image = pygame.image.load(self.settings.alien_file).convert_alpha()
        self.image_right = pygame.transform.scale(image, 
            (self.settings.alien_w, self.settings.alien_h))
        self.image_left = pygame.transform.flip(self.image_right, True, False)

    def current_pattern(self) -> str:
        patterns = self.settings.fleet_patterns
        return patterns[(self.game.game_stats.level - 1) % len(patterns)]

    def create_fleet(self) -> None:
        self.fleet_direction = self.settings.fleet_direction

        cells, cols = self._pattern_builders[self.current_pattern()]()

        pitch_x = self.settings.fleet_pitch_x
        pitch_y = self.settings.fleet_pitch_y
        fleet_px_w = (cols - 1) * pitch_x + self.settings.alien_w
        x_offset = (self.settings.screen_w - fleet_px_w) // 2
        y_offset = self.settings.fleet_top_margin

        for col, row in cells:
            self._create_alien(x_offset + col * pitch_x, y_offset + row * pitch_y)

    def _max_rows(self) -> int:
        max_by_width = (self.settings.screen_w // self.settings.fleet_pitch_x + 1) // 2
        return max(1, min(self.settings.fleet_rows, max_by_width))

    def _wedge_cells(self) -> tuple:
        rows = self._max_rows()
        cols = 2 * rows - 1
        cells = [(col, row) for row in range(rows) for col in range(rows, cols - row)]
        return cells, cols

    def _cross_cells(self) -> tuple:
        rows = self._max_rows()
        cols = 2 * rows - 1
        mid_col = cols // 2
        if rows % 2:
            bar_rows = {rows // 2}
        else:
            bar_rows = {rows // 2 - 1, rows // 2}
        cells = [(col, row) for row in range(rows) for col in range(cols)
                 if abs(col - mid_col) <= 1 or row in bar_rows]
        return cells, cols

    def _create_alien(self, current_x: int, current_y: int) -> None:
        new_alien = Alien(self, current_x, current_y)
        self.fleet.add(new_alien)

    # movement and collision

    def _check_fleet_edges(self) -> None:
        alien: Alien
        for alien in self.fleet:
            if alien.check_edges():
                self._drop_alien_fleet()
                self.fleet_direction *= -1
                break

    
    def _drop_alien_fleet(self) -> None:
        for alien in self.fleet:
            alien.y += self.fleet_drop_speed

    def update_fleet(self) -> None:
        self._check_fleet_edges()
        self.fleet.update()

    def draw(self) -> None:
        alien: 'Alien'
        for alien in self.fleet:
            alien.draw_alien()

    def check_collisions(self, other_group):
        return pygame.sprite.groupcollide(self.fleet, other_group, True, True)

    def check_fleet_bottom(self):
        alien: Alien
        for alien in self.fleet:
            if alien.rect.bottom >= self.settings.screen_h:
                return True
        return False

    def check_destroyed_status(self):
        return not self.fleet