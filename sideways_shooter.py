import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from ship import Ship
from bullet import Bullet
from trash import Trash
from button import Button
import sound_effects as se


class SidewaysShooter:
    """Overall class to manage game assets and behaviour."""

    def __init__(self):
        """Initialise the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Sideways Shooter")

        # Create an instance to store game statistics,
        # and create a scoreboard.
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.trashes = pygame.sprite.Group()

        self._create_pieces()

        # Start Sideways Shooter in an inactive state.
        self.game_active = False

        # Make the play button.
        self.play_button = Button(self, "Play")

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_trashes()
                
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            self._start_game()

    def _start_game(self):
        """Start a new game."""
        # Reset the game settings.
        self.settings.initialise_dynamic_settings()

        # Reset the game statistics.
        self.stats.reset_stats()
        self.sb.prep_images()
        self.game_active = True

        # Get rid of any remaining bullets and trashes.
        self.bullets.empty()
        self.trashes.empty()

        # Create a new pieces of trash and center the ship.
        self._create_pieces()
        self.ship.center_ship()

        # Hide the mouse cursor.
        pygame.mouse.set_visible(False)
        
    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False        

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            se.shooting_sound.play()

    def _update_bullets(self):
        """Update position of bullets and get rid of old bullet."""
        # Update bullet positions.
        self.bullets.update()

        # Get rid of bullets that have disappeared.
        for bullet in self.bullets.copy():
            if bullet.rect.left >= self.screen.get_rect().right: 
                self.bullets.remove(bullet)

        self._check_bullet_trash_collisions()

    def _check_bullet_trash_collisions(self):
        """Respond to bullet-trash collisions."""
        # Remove any bullets and pieces of trash that have collided.
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.trashes, True, True)
        
        if collisions:
            for trashes in collisions.values():
                self.stats.score += self.settings.trash_points * len(trashes)
            self.sb.prep_score()
            self.sb.check_high_score()
            se.explosion_sound.play()
        
        if not self.trashes:
            self._start_new_level()

    def _start_new_level(self):
        """Start a new level when pieces of trash are destroyed."""
        # Destroy existing bullets and create new pieces of trash.
        self.bullets.empty()
        self._create_pieces()
        self.settings.increase_speed()

        # Increase level
        self.stats.level += 1
        self.sb.prep_level()

    def _ship_hit(self):
        """Respond to the ship being hit by a trash."""
        if self.stats.ships_left > 0:
            # Decrement ships_left, and update scoreboard.
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            # Get rid of any remaining bullets and trashes.
            self.bullets.empty()
            self.trashes.empty()

            # Create new pieces of trash and center the ship.
            self._create_pieces()
            self.ship.center_ship()

            # Pause.
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _update_trashes(self):
        """Update positions of pieces of trash."""
        self.trashes.update()

        # Look for trash-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.trashes):
            self._ship_hit()

        # Look for trashes hitting the left edge of the screen.
        self._check_trashes_left_edge()
    
    def _check_trashes_left_edge(self):
        """Check if any trashes have reached the left edge of the screen."""
        for trash in self.trashes.sprites():
            if trash.rect.left <= 0:
                # Treat this the same as if the ship got hit.
                self._ship_hit()
                break

    def _create_pieces(self):
        """Create the pieces of trash."""
        # Create a piece of trash and keep adding till there's no room left.
        # Spacing between pieces of trash is one trash width and height.
        trash = Trash(self)
        trash_width, trash_height,  = trash.rect.size

        current_x = 5 * trash_width
        current_y = trash_height
        while current_x < (self.settings.screen_width - trash_width):
            while current_y < (self.settings.screen_height - 4 * trash_height):
                self._create_trash(current_x, current_y)
                current_y += 2 * trash_height

            # Finished a column; reset y value, and increment x value.
            current_y = trash_height
            current_x += 2 * trash_width

    def _create_trash(self, x_position, y_position):
        """Create a piece of trash and place it in the column."""
        new_trash = Trash(self)
        new_trash.x = x_position
        new_trash.rect.y = y_position
        new_trash.rect.x = x_position
        self.trashes.add(new_trash)

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_colour)
        self.ship.blitme()
        for bullet in self.bullets.sprites(): 
            bullet.draw_bullet()

        self.trashes.draw(self.screen)

        # Draw the score information.
        self.sb.show_score()

        # Draw the play button if the game is inactive.
        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()


if __name__ == '__main__':
    # Make a game instance, and run the game.
    ss = SidewaysShooter()
    ss.run_game()
