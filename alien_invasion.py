import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal
# from alien import Alien
from alien_fleet import AlienFleet
from time import sleep
from button import Button
from hud import HUD
from menu import MenuScreen
from explosion import Explosion
from audio import AudioManager

MENU = 'menu'
PLAYING = 'playing'
GAME_OVER = 'game_over'

class AlienInvasion:
    """game assets and behavior"""
    def __init__(self) -> None:
        """running game"""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
            )
        pygame.display.set_caption(self.settings.name)

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg, 
            (self.settings.screen_w, self.settings.screen_h)
            )

        self.game_stats = GameStats(self)
        self.HUD = HUD(self)
        self.running = True
        self.clock = pygame.time.Clock()

        self.audio = AudioManager(self.settings)

        self.explosions = pygame.sprite.Group()

        self.ship = Ship(self, Arsenal(self))
        self.alien_fleet = AlienFleet(self)

        self.play_button = Button(self, 'Play')
        self.menu = MenuScreen(self)
        self.state = MENU

    def run_game(self) -> None:
        """game loop"""
        while self.running:
            self._check_events()
            if self.state == PLAYING:
                self.ship.update()
                self.alien_fleet.update_fleet()
                self._check_collisions()

            self.explosions.update()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_collisions(self):
        # check collisions for ship
        if self.ship.check_collisions(self.alien_fleet.fleet):
            self._lose_life()
            if self.state != PLAYING:
                return

        collisions = self.alien_fleet.check_collisions(self.ship.arsenal.arsenal)
        if collisions:
            self.audio.play_explosion()
            for alien in collisions:
                self.explosions.add(Explosion(self, alien.rect.center))
            self.game_stats.update(collisions)
            self.HUD.update_scores()

        if self.alien_fleet.check_destroyed_status():
            self.game_stats.update_level()
            self.settings.increase_difficulty()
            self._reset_level()
            self.HUD.update_level()

    def _lose_life(self) -> None:
        self.audio.play_impact()
        self.game_stats.ships_left -= 1
        if self.game_stats.ships_left > 0:
            self._reset_level()
            sleep(0.5)
        else:
            self._game_over()

    def _game_over(self) -> None:
        self.state = GAME_OVER
        self.ship.moving_left = False
        self.ship.moving_right = False
        self.game_stats.save_scores()
        self.HUD.update_scores()
        self.play_button.set_msg('Play Again')
        pygame.mouse.set_visible(True)
        self.audio.play_endgame()
        
    def _reset_level(self):
        self.ship.arsenal.arsenal.empty()
        self.alien_fleet.fleet.empty()
        self.alien_fleet.create_fleet()

    def restart_game(self):
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.explosions.empty()
        self.ship.moving_left = False
        self.ship.moving_right = False
        self.ship._center_ship()
        self._reset_level()
        self.HUD.update_scores()
        self.HUD.update_level()
        self.state = PLAYING
        pygame.mouse.set_visible(False)
        self.audio.play_bgm()

    def _update_screen(self) -> None:
        self.screen.blit(self.bg, (0,0))
        self.explosions.draw(self.screen)
        self.ship.draw()
        self.alien_fleet.draw()
        self.HUD.draw()

        if self.state != PLAYING:
            self.menu.draw(game_over=self.state == GAME_OVER)

        pygame.display.flip()

    def _check_events(self) -> None: 
        """closing the game"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_button_clicked()

    def _check_button_clicked(self):
        mouse_pos = pygame.mouse.get_pos()
        if self.state != PLAYING and self.play_button.check_clicked(mouse_pos):
            self.audio.play_click()
            self.restart_game()

    def _check_keyup_events(self, event) -> None:
        if event.key == pygame.K_d:
            self.ship.moving_right = False
        elif event.key == pygame.K_a:
            self.ship.moving_left = False

    def _check_keydown_events(self, event) -> None:
        if event.key == pygame.K_d:
            self._quit()

        if self.state != PLAYING:
            return
        
        if event.key == pygame.K_d:
            self.ship.moving_right =True

        elif event.key == pygame.K_a:
            self.ship.moving_left = True

        elif event.key == pygame.K_SPACE:
            if self.ship.fire():
                self.audio.play_laser()

    def _quit(self) -> None:
        self.running = False
        self.game_stats.save_scores()
        pygame.quit()
        sys.exit()

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()