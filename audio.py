import pygame
from typing import Optional

class AudioManager:
    """contains every in-game sound for efficiency"""

    def __init__(self, settings) -> None:
        self.settings = settings
        self._current_music: Optional[str] = None

        if pygame.mixer.get_init() is None:
            try:
                pygame.mixer.init()
            except pygame.error as e:
                print(f'Audio disabled: {e}')

        self.enabled = pygame.mixer.get_init() is not None

        self.laser = self._load_sound(settings.laser_sound, 0.5)
        self.impact = self._load_sound(settings.impact_sound, 1.0)
        self.explosion = self._load_sound(settings.explosion_sound, 0.2)
        self.click = self._load_sound(settings.click_sound, settings.click_volume)

    def _load_sound(self, path, volume: float):
        if not self.enabled:
            return None
        try:
            sound = pygame.mixer.Sound(str(path))
            sound.set_volume(volume)
            return sound
        except (pygame.error, FileNotFoundError) as e:
            print(f'Could not load sound {path}: {e}')
            return None

    def play_laser(self) -> None:
        if self.laser:
            self.laser.play()
            self.laser.fadeout(900)

    def play_impact(self) -> None:
        if self.impact:
            self.impact.play()
            self.impact.fadeout(500)

    def play_explosion(self) -> None:
        if self.explosion:
            self.explosion.play()

    def play_click(self) -> None:
        if self.click:
            self.click.play()