import pygame
from fonts import get_theme_font
# from alien_invasion import AlienInvasion
# from typing import TYPE_CHECKING

# if TYPE_CHECKING:
    

class HUD:

    def __init__(self, game) -> None:
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.game_stats = game.game_stats

        s = self.settings
        self.label_font = get_theme_font(s, s.hud_label_size)
        self.value_font = get_theme_font(s, s.hud_value_size)
        self.padding = 20
        self.top = 12
        self.stats: dict = {}

        self._build_panel()
        self._setup_life_image()
        self._ships_label = self.label_font.render('SHIPS', True, s.label_color)
        self.update_scores()
        self.update_level()

    def _build_panel(self) -> None:

        s = self.settings
        self.panel = pygame.Surface((self.boundaries.width, s.hud_bar_h), pygame.SRCALPHA)
        self.panel.fill(s.panel_color)

    def _setup_life_image(self) -> None:
        self.life_image = pygame.image.load(self.settings.ship_file)
        self.life_image = pygame.transform.scale(self.life_image, (
            self.settings.ship_w, self.settings.ship_h
            ))
        self.life_rect = self.life_image.get_rect()

    def _make_stat(self, key: str, label: str, value: str, align: str, x: int, value_color) -> None:
        