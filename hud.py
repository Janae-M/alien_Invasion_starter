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
        label_img = self.label_font.render(label, True, self.settings.label_color)
        value_img = self.value_font.render(value, True, value_color)
        label_rect = label_img.get_rect(**{align: x, 'top': self.top})
        value_rect = value_img.get_rect(**{align: x, 'top': label_rect.bottom + 4})
        self.stats[key] = (label_img, label_rect, value_img, value_rect)

    def update_scores(self) -> None:
        s = self.settings
        w = self.boundaries.width
        stats = self.game_stats
        self._make_stat('hi', 'MAX SCORE', f'{stats.hi_score:}', 'centerx',
            self.boundaries.centerx, s.hi_score_color)
        self._make_stat('max', 'MAX SCORE', f'{stats.max_score:}', 'right',
            w - self.padding - 220, s.text_color)
        self._make_stat('score', 'SCORE', f'{stats.score:}', 'right',
            w - self.padding, s.text_color)

    def update_level(self) -> None:
        self._make_stat('level', 'LEVEL', str(self.game_stats.level), 'left',
            200, self.settings.accent_color)

    def _draw_lives(self) -> None:
        label_rect = self._ships_label.get_rect(left=self.padding, top=self.top)
        self.screen.blit(self._ships_label, label_rect)
        current_x = self.padding
        current_y = label_rect.bottom + 4
        for _ in range(self.game_stats.ships_left):
            self.screen.blit(self.life_image, (current_x, current_y))
            current_x += self.life_rect.width + 8

    def draw(self) -> None:
        bar_h = self.settings.hud_bar_h
        self.screen.blit(self.panel, (0,0))
        pygame.draw.line(self.screen, self.settings.accent_color,
            (0, bar_h - 1), (self.boundaries.width, bar_h -1), 2)
        for label_img, label_rect, value_img, value_rect in self.stats.values():
            self.screen.blit(label_img, label_rect)
            self.screen.blit(value_img, value_rect)
        self._draw_lives()