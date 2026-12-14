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

        self.enable = pygame.mixer.get_init() is not None

        self.laser = self._load_sound(settings.laser_sound, 0.5)