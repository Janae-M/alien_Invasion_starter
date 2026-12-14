from pathlib import Path
class Settings:

    def __init__(self):
        """Game element settings"""
        self.name: str = 'Alien Invasion'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'Spacebackground.png'
        self.difficulty_scale = 1.1
        self.scores_file = Path.cwd() / 'Assets' / 'file' / 'score.json'

        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'ship3.png'
        self.ship_w = 40
        self.ship_h = 60

        self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'laser_beam.png'
        self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'laser_sound.mp3'
        self.impact_sound = Path.cwd() / 'Assets' / 'sound' / 'impactSound.mp3'

        self.alien_file = Path.cwd() / 'Assets' / 'images' / 'enemyship.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1
        self.fleet_patterns = ['wedge', 'cross']
        self.fleet_rows = 6
        self.fleet_pitch_x = int(self.alien_w * 1.5)
        self.fleet_pitch_y = int(self.alien_h * 1.5)
        self.fleet_top_margin = 120

        self.explosion_sound = Path.cwd() / 'Assets' / 'sound' / 'loud_explosion.mp3'
        self.explosion_size = 90
        self.explosion_frames= 12
        self.explosion_frame_delay = 2

        sound_dir = Path.cwd() / 'Assets' / 'sound'
        self.click_sound = sound_dir / 'button_click.mp3'
        self.bgm_file = sound_dir / 'BGM.mp3'
        self.endgame_file = sound_dir / 'endgame_music.mp3'
        self.click_volume = 0.7
        self.bgm_volume = 0.35
        self.endgame_volume = 0.5
        self.music_fade_ms = 500

        self.font_stack_display = ['Trebuchet MS', 'Verdana', 'Arial', 'Helvetica', 'DejaVu Sans', 'Liberation Sans']
        self.font_stack_mono = ['Courier New', 'Lucida Console', 'Consolas', 'DejaVu Sans Mono', 'Liberation Mono']

        self.text_color = (255, 255, 255)
        self.accent_color = (0, 230, 255)
        self.hi_score_color = (255, 210, 60)
        self.danger_color = (255, 80, 80)
        self.label_color = (140, 160, 190)
        self.panel_color = (8, 12, 30, 200)
        self.overlay_color = (0, 0, 10, 170)

        self.button_w = 240
        self.button_h = 60
        self.button_y_offset = 60
        self.button_color = (0, 135, 50)
        self.button_hover_color = (30, 185, 90)
        self.button_border_color = (170, 255, 200)
        self.button_font_size = 30

        self.hud_bar_h = 80
        self.hud_label_size = 14
        self.hud_value_size = 24
        self.title_font_size = 72
        self.subtitle_font_size = 24
        self.hint_font_size = 16

    def initialize_dynamic_settings(self) -> None:
        self.ship_speed = 5
        self.starting_ship_count = 3

        self.bullet_w = 80
        self.bullet_h = 80
        self.bullet_speed = 7
        self.bullet_amount = 5

        self.fleet_speed = 2
        self.fleet_drop_speed = 40
        self.alien_points = 50 

    def increase_difficulty(self) -> None:
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale