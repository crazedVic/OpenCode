import random
import string
import sys

import pygame


# Predefined word list with general categories (same as text version)
WORDS = [
    ("animal", "elephant"),
    ("animal", "giraffe"),
    ("animal", "kangaroo"),
    ("animal", "penguin"),
    ("animal", "rhinoceros"),
    ("animal", "butterfly"),
    ("food", "sandwich"),
    ("food", "strawberry"),
    ("food", "chocolate"),
    ("food", "pineapple"),
    ("food", "broccoli"),
    ("food", "avocado"),
    ("fruit", "watermelon"),
    ("fruit", "blueberry"),
    ("fruit", "raspberry"),
    ("fruit", "mango"),
    ("fruit", "coconut"),
    ("fruit", "pomegranate"),
    ("sport", "basketball"),
    ("sport", "volleyball"),
    ("sport", "swimming"),
    ("sport", "gymnastics"),
    ("sport", "tennis"),
    ("sport", "baseball"),
    ("geography", "australia"),
    ("geography", "brazil"),
    ("geography", "canada"),
    ("geography", "denmark"),
    ("geography", "egypt"),
    ("geography", "finland"),
    ("object", "notebook"),
    ("object", "umbrella"),
    ("object", "backpack"),
    ("object", "headphones"),
    ("object", "calculator"),
    ("object", "television"),
    ("profession", "engineer"),
    ("profession", "doctor"),
    ("profession", "teacher"),
    ("profession", "artist"),
    ("profession", "chef"),
    ("profession", "musician"),
    ("adjective", "beautiful"),
    ("adjective", "brilliant"),
    ("adjective", "wonderful"),
    ("adjective", "amazing"),
    ("adjective", "fantastic"),
    ("adjective", "exciting"),
    ("geography", "mountain"),
    ("geography", "beach"),
    ("geography", "forest"),
    ("geography", "desert"),
    ("geography", "island"),
    ("geography", "canyon"),
    ("technology", "computer"),
    ("technology", "smartphone"),
    ("technology", "internet"),
    ("technology", "software"),
    ("technology", "hardware"),
    ("technology", "robotics"),
    ("science", "biology"),
    ("science", "chemistry"),
    ("science", "physics"),
    ("science", "geology"),
    ("science", "astronomy"),
    ("science", "microscope"),
    ("science", "molecule"),
    ("science", "laboratory"),
    ("science", "gravity"),
    ("science", "experiment"),
    ("music", "guitar"),
    ("music", "piano"),
    ("music", "violin"),
    ("music", "trumpet"),
    ("music", "drummer"),
    ("music", "melody"),
    ("music", "harmony"),
    ("music", "rhythm"),
    ("music", "orchestra"),
    ("music", "symphony"),
    ("vehicle", "airplane"),
    ("vehicle", "helicopter"),
    ("vehicle", "bicycle"),
    ("vehicle", "motorcycle"),
    ("vehicle", "submarine"),
    ("vehicle", "scooter"),
    ("vehicle", "tractor"),
    ("vehicle", "ambulance"),
    ("vehicle", "spaceship"),
    ("vehicle", "locomotive"),
    ("weather", "sunshine"),
    ("weather", "thunderstorm"),
    ("weather", "lightning"),
    ("weather", "rainfall"),
    ("weather", "snowflake"),
    ("weather", "hurricane"),
    ("weather", "tornado"),
    ("weather", "blizzard"),
    ("weather", "forecast"),
    ("weather", "temperature"),
    ("space", "galaxy"),
    ("space", "planet"),
    ("space", "asteroid"),
    ("space", "comet"),
    ("space", "satellite"),
    ("space", "telescope"),
    ("space", "nebula"),
    ("space", "meteorite"),
    ("space", "orbit"),
    ("space", "cosmos"),
    ("history", "pyramid"),
    ("history", "empire"),
    ("history", "pharaoh"),
    ("history", "knighthood"),
    ("history", "renaissance"),
    ("history", "artifact"),
    ("history", "chronicle"),
    ("history", "monument"),
    ("history", "civilization"),
    ("history", "archaeology"),
    ("nature", "waterfall"),
    ("nature", "meadow"),
    ("nature", "volcano"),
    ("nature", "riverbank"),
    ("nature", "thunder"),
    ("nature", "wildlife"),
    ("nature", "rainforest"),
    ("nature", "glacier"),
    ("nature", "savanna"),
    ("nature", "valley"),
    ("household", "refrigerator"),
    ("household", "microwave"),
    ("household", "bookshelf"),
    ("household", "cushion"),
    ("household", "blanket"),
    ("household", "toothbrush"),
    ("household", "wardrobe"),
    ("household", "dishwasher"),
    ("household", "lampstand"),
    ("household", "doormat"),
    ("school", "homework"),
    ("school", "classroom"),
    ("school", "blackboard"),
    ("school", "backpack"),
    ("school", "notebook"),
    ("school", "calculator"),
    ("school", "graduation"),
    ("school", "principal"),
    ("school", "scholarship"),
    ("school", "timetable"),
]


SCREEN_WIDTH = 980
SCREEN_HEIGHT = 650
FPS = 60
MAX_WRONG_GUESSES = 8

# Colors
BG = (26, 34, 45)
PANEL = (35, 46, 60)
TEXT = (236, 242, 248)
MUTED = (170, 183, 198)
GOOD = (88, 201, 125)
BAD = (230, 95, 95)
ACCENT = (77, 174, 255)
BUTTON_BG = (52, 66, 84)
BUTTON_BG_HOVER = (66, 84, 106)
CONFETTI_COLORS = [
    (255, 99, 132),
    (255, 205, 86),
    (75, 192, 192),
    (54, 162, 235),
    (153, 102, 255),
    (88, 201, 125),
]


class HangmanGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Hangman")
        self.clock = pygame.time.Clock()

        self.font_title = pygame.font.Font(None, 54)
        self.font_large = pygame.font.Font(None, 42)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 26)
        self.font_hint = pygame.font.Font(None, 18)
        self.font_dialog = pygame.font.Font(None, 64)

        self.wins = 0
        self.losses = 0
        self.buttons = {
            "reset": pygame.Rect(520, 510, 110, 42),
            "new": pygame.Rect(646, 510, 110, 42),
            "quit": pygame.Rect(772, 510, 110, 42),
        }
        self.letters_start_x = 520
        self.letters_title_y = 330
        self.letters_grid_y = 365
        self.letter_size = 32
        self.letter_gap = 8
        self.win_play_again_button = pygame.Rect((SCREEN_WIDTH - 220) // 2, 332, 220, 52)
        self.confirm_yes_button = pygame.Rect((SCREEN_WIDTH - 260) // 2, 346, 120, 48)
        self.confirm_no_button = pygame.Rect((SCREEN_WIDTH - 260) // 2 + 140, 346, 120, 48)
        self.confirm_action = None
        self.confetti_particles = []
        self.word_pool = []
        self.new_round()

    def refill_word_pool(self):
        self.word_pool = WORDS[:]
        random.shuffle(self.word_pool)

    def get_next_word(self):
        if not self.word_pool:
            self.refill_word_pool()
        return self.word_pool.pop()

    def new_round(self):
        self.category, self.word = self.get_next_word()
        self.guessed_letters = set()
        self.wrong_guesses = 0
        self.status = "playing"  # playing, won, lost
        self.last_feedback = "Type a letter key to guess."
        self.last_feedback_color = MUTED
        self.confetti_particles = []

    def guess_letter(self, letter):
        if self.status != "playing":
            return
        if letter in self.guessed_letters:
            self.last_feedback = f"You already guessed '{letter.upper()}'."
            self.last_feedback_color = MUTED
            return

        self.guessed_letters.add(letter)
        if letter in self.word.lower():
            self.last_feedback = f"Good guess: '{letter.upper()}' is in the word."
            self.last_feedback_color = GOOD
            if all(char in self.guessed_letters for char in self.word.lower()):
                self.status = "won"
                self.wins += 1
                self.last_feedback = "You won!"
                self.last_feedback_color = GOOD
                self.start_confetti()
        else:
            self.wrong_guesses += 1
            self.last_feedback = f"Wrong guess: '{letter.upper()}'."
            self.last_feedback_color = BAD
            if self.wrong_guesses >= MAX_WRONG_GUESSES:
                self.status = "lost"
                self.losses += 1
                self.last_feedback = f"Game over! The word was {self.word.upper()}. Click New to play again."
                self.last_feedback_color = BAD

    def start_confetti(self):
        self.confetti_particles = []
        for _ in range(180):
            self.confetti_particles.append(
                {
                    "x": random.uniform(40, SCREEN_WIDTH - 40),
                    "y": random.uniform(-220, -10),
                    "vx": random.uniform(-70, 70),
                    "vy": random.uniform(80, 220),
                    "size": random.randint(4, 9),
                    "color": random.choice(CONFETTI_COLORS),
                }
            )

    def update_confetti(self, dt):
        if self.status != "won":
            return
        gravity = 250
        for particle in self.confetti_particles:
            particle["vy"] += gravity * dt
            particle["x"] += particle["vx"] * dt
            particle["y"] += particle["vy"] * dt
            if particle["y"] > SCREEN_HEIGHT + 20:
                particle["y"] = random.uniform(-220, -10)
                particle["x"] = random.uniform(40, SCREEN_WIDTH - 40)
                particle["vx"] = random.uniform(-70, 70)
                particle["vy"] = random.uniform(80, 220)

    def handle_button_click(self, mouse_pos):
        if self.buttons["reset"].collidepoint(mouse_pos):
            self.confirm_action = "reset_all"
            return True
        if self.buttons["new"].collidepoint(mouse_pos):
            self.confirm_action = "new_word_loss"
            return True
        if self.buttons["quit"].collidepoint(mouse_pos):
            return False
        return True

    def apply_confirmation(self):
        if self.confirm_action == "reset_all":
            self.wins = 0
            self.losses = 0
            self.new_round()
            self.last_feedback = "All stats reset to 0."
            self.last_feedback_color = MUTED
        elif self.confirm_action == "new_word_loss":
            self.losses += 1
            self.new_round()
            self.last_feedback = "New word started. +1 loss applied."
            self.last_feedback_color = BAD
        self.confirm_action = None

    def handle_confirmation_click(self, mouse_pos):
        if self.confirm_yes_button.collidepoint(mouse_pos):
            self.apply_confirmation()
            return True
        if self.confirm_no_button.collidepoint(mouse_pos):
            self.confirm_action = None
            self.last_feedback = "Action canceled."
            self.last_feedback_color = MUTED
            return True
        return True

    def handle_letter_click(self, mouse_pos):
        for idx, letter in enumerate(string.ascii_uppercase):
            row, col = divmod(idx, 9)
            x = self.letters_start_x + col * (self.letter_size + self.letter_gap)
            y = self.letters_grid_y + row * (self.letter_size + self.letter_gap)
            rect = pygame.Rect(x, y, self.letter_size, self.letter_size)
            if rect.collidepoint(mouse_pos):
                self.guess_letter(letter.lower())
                return True
        return False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.confirm_action:
                    self.handle_confirmation_click(event.pos)
                    continue
                if self.status == "won":
                    if self.win_play_again_button.collidepoint(event.pos):
                        self.new_round()
                    continue
                if not self.handle_button_click(event.pos):
                    return False
                if self.handle_letter_click(event.pos):
                    continue
                continue
            if event.type == pygame.KEYDOWN:
                if self.status == "won" or self.confirm_action:
                    continue
                if event.unicode and event.unicode.lower() in string.ascii_lowercase:
                    self.guess_letter(event.unicode.lower())
        return True

    def update(self, dt):
        self.update_confetti(dt)

    def display_word(self):
        return " ".join(
            letter.upper() if letter.lower() in self.guessed_letters else "_"
            for letter in self.word
        )

    def draw_text(self, text, font, color, x, y):
        surface = font.render(text, True, color)
        self.screen.blit(surface, (x, y))

    def draw_panel(self):
        pygame.draw.rect(self.screen, PANEL, (20, 20, SCREEN_WIDTH - 40, SCREEN_HEIGHT - 40), border_radius=16)

    def draw_hangman(self):
        x0, y0 = 120, 510
        beam_len = 210
        rope_drop = 58

        # Gallows
        pygame.draw.line(self.screen, TEXT, (x0 - 40, y0), (x0 + 120, y0), 8)
        pygame.draw.line(self.screen, TEXT, (x0, y0), (x0, y0 - 320), 8)
        pygame.draw.line(self.screen, TEXT, (x0, y0 - 320), (x0 + beam_len, y0 - 320), 8)
        pygame.draw.line(self.screen, TEXT, (x0 + beam_len, y0 - 320), (x0 + beam_len, y0 - 320 + rope_drop), 4)

        # Body parts in 8 steps
        anchor_x = x0 + beam_len
        anchor_y = y0 - 320 + rope_drop

        if self.wrong_guesses >= 1:
            pygame.draw.circle(self.screen, TEXT, (anchor_x, anchor_y + 35), 35, 4)
        if self.wrong_guesses >= 2:
            pygame.draw.line(self.screen, TEXT, (anchor_x, anchor_y + 70), (anchor_x, anchor_y + 185), 5)
        if self.wrong_guesses >= 3:
            pygame.draw.line(self.screen, TEXT, (anchor_x, anchor_y + 100), (anchor_x - 50, anchor_y + 145), 5)
        if self.wrong_guesses >= 4:
            pygame.draw.line(self.screen, TEXT, (anchor_x, anchor_y + 100), (anchor_x + 50, anchor_y + 145), 5)
        if self.wrong_guesses >= 5:
            pygame.draw.line(self.screen, TEXT, (anchor_x, anchor_y + 185), (anchor_x - 45, anchor_y + 250), 5)
        if self.wrong_guesses >= 6:
            pygame.draw.line(self.screen, TEXT, (anchor_x, anchor_y + 185), (anchor_x + 45, anchor_y + 250), 5)
        if self.wrong_guesses >= 7:
            pygame.draw.circle(self.screen, BAD, (anchor_x - 12, anchor_y + 30), 3)
            pygame.draw.circle(self.screen, BAD, (anchor_x + 12, anchor_y + 30), 3)
        if self.wrong_guesses >= 8:
            pygame.draw.line(self.screen, BAD, (anchor_x - 14, anchor_y + 52), (anchor_x + 14, anchor_y + 52), 2)

    def draw_used_letters(self, start_x, start_y, title_y):
        alphabet = string.ascii_uppercase
        size = self.letter_size
        gap = self.letter_gap

        self.draw_text("LETTERS", self.font_medium, TEXT, start_x, title_y)
        for idx, letter in enumerate(alphabet):
            row, col = divmod(idx, 9)
            x = start_x + col * (size + gap)
            y = start_y + row * (size + gap)
            letter_lower = letter.lower()
            guessed = letter_lower in self.guessed_letters
            if guessed and letter_lower in self.word.lower():
                color = GOOD
                border = GOOD
            elif guessed:
                color = BAD
                border = BAD
            else:
                color = TEXT
                border = ACCENT
            pygame.draw.rect(self.screen, border, (x, y, size, size), width=2, border_radius=5)
            text_surface = self.font_small.render(letter, True, color)
            self.screen.blit(
                text_surface,
                (x + (size - text_surface.get_width()) // 2, y + (size - text_surface.get_height()) // 2),
            )

    def draw_buttons(self):
        if self.status == "won":
            return
        mouse_pos = pygame.mouse.get_pos()
        button_labels = {
            "reset": "Reset",
            "new": "New",
            "quit": "Quit",
        }

        for key, rect in self.buttons.items():
            bg_color = BUTTON_BG_HOVER if rect.collidepoint(mouse_pos) else BUTTON_BG
            pygame.draw.rect(self.screen, bg_color, rect, border_radius=8)
            pygame.draw.rect(self.screen, ACCENT, rect, width=2, border_radius=8)
            label = self.font_small.render(button_labels[key], True, TEXT)
            self.screen.blit(
                label,
                (rect.x + (rect.width - label.get_width()) // 2, rect.y + (rect.height - label.get_height()) // 2),
            )

    def draw_confetti(self):
        if self.status != "won":
            return
        for particle in self.confetti_particles:
            pygame.draw.rect(
                self.screen,
                particle["color"],
                (int(particle["x"]), int(particle["y"]), particle["size"], particle["size"]),
                border_radius=2,
            )

    def draw_win_dialog(self):
        if self.status != "won":
            return

        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))

        dialog_rect = pygame.Rect((SCREEN_WIDTH - 460) // 2, 190, 460, 240)
        pygame.draw.rect(self.screen, PANEL, dialog_rect, border_radius=14)
        pygame.draw.rect(self.screen, ACCENT, dialog_rect, width=3, border_radius=14)

        win_text = self.font_dialog.render("YOU WIN", True, GOOD)
        self.screen.blit(
            win_text,
            (dialog_rect.centerx - win_text.get_width() // 2, dialog_rect.y + 42),
        )

        mouse_pos = pygame.mouse.get_pos()
        button_color = BUTTON_BG_HOVER if self.win_play_again_button.collidepoint(mouse_pos) else BUTTON_BG
        pygame.draw.rect(self.screen, button_color, self.win_play_again_button, border_radius=10)
        pygame.draw.rect(self.screen, GOOD, self.win_play_again_button, width=2, border_radius=10)
        label = self.font_medium.render("Play Again?", True, TEXT)
        self.screen.blit(
            label,
            (
                self.win_play_again_button.centerx - label.get_width() // 2,
                self.win_play_again_button.centery - label.get_height() // 2,
            ),
        )

    def draw_confirmation_dialog(self):
        if not self.confirm_action:
            return

        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))

        dialog_rect = pygame.Rect((SCREEN_WIDTH - 560) // 2, 200, 560, 230)
        pygame.draw.rect(self.screen, PANEL, dialog_rect, border_radius=14)
        pygame.draw.rect(self.screen, ACCENT, dialog_rect, width=3, border_radius=14)

        if self.confirm_action == "new_word_loss":
            title = "Start New Word?"
            message = "This will add 1 loss to your score."
        else:
            title = "Reset All Stats?"
            message = "This will reset wins and losses to 0."

        title_surface = self.font_large.render(title, True, TEXT)
        self.screen.blit(
            title_surface,
            (dialog_rect.centerx - title_surface.get_width() // 2, dialog_rect.y + 46),
        )
        message_surface = self.font_small.render(message, True, MUTED)
        self.screen.blit(
            message_surface,
            (dialog_rect.centerx - message_surface.get_width() // 2, dialog_rect.y + 104),
        )

        mouse_pos = pygame.mouse.get_pos()
        yes_color = BUTTON_BG_HOVER if self.confirm_yes_button.collidepoint(mouse_pos) else BUTTON_BG
        no_color = BUTTON_BG_HOVER if self.confirm_no_button.collidepoint(mouse_pos) else BUTTON_BG

        pygame.draw.rect(self.screen, yes_color, self.confirm_yes_button, border_radius=10)
        pygame.draw.rect(self.screen, GOOD, self.confirm_yes_button, width=2, border_radius=10)
        yes_label = self.font_small.render("Confirm", True, TEXT)
        self.screen.blit(
            yes_label,
            (
                self.confirm_yes_button.centerx - yes_label.get_width() // 2,
                self.confirm_yes_button.centery - yes_label.get_height() // 2,
            ),
        )

        pygame.draw.rect(self.screen, no_color, self.confirm_no_button, border_radius=10)
        pygame.draw.rect(self.screen, BAD, self.confirm_no_button, width=2, border_radius=10)
        no_label = self.font_small.render("Cancel", True, TEXT)
        self.screen.blit(
            no_label,
            (
                self.confirm_no_button.centerx - no_label.get_width() // 2,
                self.confirm_no_button.centery - no_label.get_height() // 2,
            ),
        )

    def draw(self):
        self.screen.fill(BG)
        self.draw_panel()
        self.draw_hangman()
        self.draw_confetti()

        info_x = 520
        title_y = 45
        stats_y = 105
        word_y = 225
        letters_title_y = self.letters_title_y
        letters_grid_y = self.letters_grid_y

        self.draw_text("HANGMAN", self.font_title, TEXT, info_x, title_y)
        self.draw_text(f"Category: {self.category.title()}", self.font_medium, ACCENT, info_x, stats_y)
        self.draw_text(f"Wins: {self.wins}    Losses: {self.losses}", self.font_medium, TEXT, info_x, stats_y + 40)

        self.draw_text(self.display_word(), self.font_large, TEXT, info_x, word_y)

        self.draw_used_letters(info_x, letters_grid_y, letters_title_y)
        self.draw_buttons()
        self.draw_text(self.last_feedback, self.font_small, self.last_feedback_color, 70, 560)
        controls = "Type or click letters to guess | Use buttons for New, Reset, and Quit"
        self.draw_text(controls, self.font_hint, MUTED, 70, 602)
        self.draw_win_dialog()
        self.draw_confirmation_dialog()
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(FPS) / 1000.0
            running = self.handle_events()
            self.update(dt)
            self.draw()
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    HangmanGame().run()
