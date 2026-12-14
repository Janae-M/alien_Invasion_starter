import pygame
from fonts import get_font, get_theme_font 

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class MenuScreen:

    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.game_stats = game.game_stats

        s = self.settings
        self.title_font = get_theme_font(s, s.title_font_size)
        self.sub_font = get_theme_font(s, s.subtitle_font_size)
        self.hint_font = get_font(s.font_stack_mono, s.hint_font_size, bold=True)

        self.dim = pygame.Surface(self.boundaries.size, pygame.SRCALPHA)
        self.dim.fill(s.overlay_color)

    def _blit_center(self, text: str, font, color, centery: int) -> None:
        image = font.render(text, True, color)
        self.screen.blit(image, image.get_rect(centerx=self.boundaries.centerx,centery=centery))

    def draw(self, game_over: bool) -> None:
        s = self.settings
        cy = self.boundaries.centery
        self.screen.blit(self.dim, (0, 0))

        if game_over:
            self._blit_center('GAME OVER', self.title_font, s.danger_color, cy - 150)
            score = self.game_stats.score
            self._blit_center(f'Final Score: {score:,}', self.sub_font, s.text_color, cy - 80)
            if score > 0 and score >=self.game_stats.hi_score:
                self._blit_center('NEW HI-SCORE!', self.sub_font, s.hi_score_color, cy -45)

        else:
            self._blit_center('ALIEN INVASION', self.title_font, s.accent_color, cy - 150)
            self._blit_center('Defend Earth from the incoming armada', self.sub_font, s.text_color, cy - 80)

        self.game.play_button.draw()
        self._blit_center('A / D move     SPACE  fire     Q quit', 
            self.hint_font, s.label_color, self.game.play_button.rect.bottom + 40)
