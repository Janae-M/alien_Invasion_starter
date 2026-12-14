import pygame.font

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Button:

    def __init__(self, game: 'AlienInvasion', msg) -> None:
        self.game= game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        self.font = get_theme_font(self.settings,
            self.settings.button_font_size)
        self.rect = pygame.Rect(0, 0, self.settings.button_w, self.settings.button_h)
        self.rect.center = (self.boundaries.centerx,
            self.boundaries.centery + self.settings.button_y_offset)
        self._prep_msg(msg)

    def _prep_msg(self, msg) -> None:
        self.msg_image = self.font.render(msg, True, 
            self.settings.text_color, None)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def set_msg(self, msg: str) -> None:
        self._prep_msg(msg)

    def draw(self) -> None:
        hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        color = self.settings.button_hover_color if hovered else self.settings.button_color
        pygame.draw.rect(self.screen, color, self.rect, border_radius=8)
        pygame.draw.rect(self.screen, self.settings.button_border_color,
            self.rect, width=2, border_radius=8)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_clicked(self, mouse_pos) -> bool:
        return self.rect.collidepoint(mouse_pos)
        