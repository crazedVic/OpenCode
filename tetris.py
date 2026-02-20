import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700
GRID_WIDTH = 10
GRID_HEIGHT = 20
CELL_SIZE = 30
GRID_OFFSET_X = (SCREEN_WIDTH - GRID_WIDTH * CELL_SIZE) // 2
GRID_OFFSET_Y = SCREEN_HEIGHT - GRID_HEIGHT * CELL_SIZE - 50

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (255, 0, 255)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)

# Tetromino shapes
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1, 1], [0, 1, 0]],  # T
    [[1, 1, 1], [1, 0, 0]],  # L
    [[1, 1, 1], [0, 0, 1]],  # J
    [[1, 1], [1, 1]],  # O
    [[0, 1, 1], [1, 1, 0]],  # S
    [[1, 1, 0], [0, 1, 1]]   # Z
]

# Tetromino colors
COLORS = [CYAN, PURPLE, ORANGE, BLUE, YELLOW, GREEN, RED]

class Tetromino:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.shape_idx = random.randint(0, len(SHAPES) - 1)
        self.shape = SHAPES[self.shape_idx]
        self.color = COLORS[self.shape_idx]
        self.rotation = 0

    def rotate(self):
        # Transpose the matrix and reverse each row for clockwise rotation
        rows = len(self.shape)
        cols = len(self.shape[0])
        rotated = [[0 for _ in range(rows)] for _ in range(cols)]
        
        for r in range(rows):
            for c in range(cols):
                rotated[c][rows - 1 - r] = self.shape[r][c]
        
        return rotated

class TetrisGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Tetris")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        self.reset_game()
        
    def reset_game(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.game_over = False
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.fall_speed = 0.5  # seconds per grid cell
        self.fall_time = 0
        
    def new_piece(self):
        return Tetromino(GRID_WIDTH // 2 - 1, 0)
        
    def valid_position(self, shape, x, y):
        for r, row in enumerate(shape):
            for c, cell in enumerate(row):
                if cell:
                    if (x + c < 0 or x + c >= GRID_WIDTH or 
                        y + r >= GRID_HEIGHT or 
                        (y + r >= 0 and self.grid[y + r][x + c])):
                        return False
        return True
        
    def merge_piece(self):
        for r, row in enumerate(self.current_piece.shape):
            for c, cell in enumerate(row):
                if cell:
                    if 0 <= self.current_piece.y + r < GRID_HEIGHT and 0 <= self.current_piece.x + c < GRID_WIDTH:
                        self.grid[self.current_piece.y + r][self.current_piece.x + c] = self.current_piece.color
                        
    def clear_lines(self):
        lines_to_clear = []
        for r in range(GRID_HEIGHT):
            if all(self.grid[r]):
                lines_to_clear.append(r)
                
        for line in lines_to_clear:
            del self.grid[line]
            self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
            
        # Update score
        if lines_to_clear:
            self.lines_cleared += len(lines_to_clear)
            self.score += [100, 300, 500, 800][min(len(lines_to_clear) - 1, 3)] * self.level
            self.level = self.lines_cleared // 10 + 1
            self.fall_speed = max(0.05, 0.5 - (self.level - 1) * 0.05)
            
    def move(self, dx, dy):
        if not self.game_over:
            if self.valid_position(self.current_piece.shape, self.current_piece.x + dx, self.current_piece.y + dy):
                self.current_piece.x += dx
                self.current_piece.y += dy
                return True
        return False
        
    def rotate_piece(self):
        if not self.game_over:
            rotated_shape = self.current_piece.rotate()
            if self.valid_position(rotated_shape, self.current_piece.x, self.current_piece.y):
                self.current_piece.shape = rotated_shape
                return True
        return False
        
    def drop(self):
        if not self.game_over:
            while self.move(0, 1):
                pass
            self.lock_piece()
            
    def lock_piece(self):
        self.merge_piece()
        self.clear_lines()
        self.current_piece = self.next_piece
        self.next_piece = self.new_piece()
        
        # Check if game is over
        if not self.valid_position(self.current_piece.shape, self.current_piece.x, self.current_piece.y):
            self.game_over = True
            
    def update(self, delta_time):
        if self.game_over:
            return
            
        self.fall_time += delta_time
        if self.fall_time >= self.fall_speed:
            self.fall_time = 0
            if not self.move(0, 1):
                self.lock_piece()
                
    def draw_grid(self):
        # Draw the grid background
        pygame.draw.rect(self.screen, BLACK, (GRID_OFFSET_X - 2, GRID_OFFSET_Y - 2, 
                                            GRID_WIDTH * CELL_SIZE + 4, GRID_HEIGHT * CELL_SIZE + 4))
        
        # Draw grid lines
        for x in range(GRID_WIDTH + 1):
            pygame.draw.line(self.screen, GRAY, 
                           (GRID_OFFSET_X + x * CELL_SIZE, GRID_OFFSET_Y),
                           (GRID_OFFSET_X + x * CELL_SIZE, GRID_OFFSET_Y + GRID_HEIGHT * CELL_SIZE))
        for y in range(GRID_HEIGHT + 1):
            pygame.draw.line(self.screen, GRAY,
                           (GRID_OFFSET_X, GRID_OFFSET_Y + y * CELL_SIZE),
                           (GRID_OFFSET_X + GRID_WIDTH * CELL_SIZE, GRID_OFFSET_Y + y * CELL_SIZE))
        
        # Draw placed blocks
        for r in range(GRID_HEIGHT):
            for c in range(GRID_WIDTH):
                if self.grid[r][c]:
                    pygame.draw.rect(self.screen, self.grid[r][c],
                                   (GRID_OFFSET_X + c * CELL_SIZE, GRID_OFFSET_Y + r * CELL_SIZE,
                                    CELL_SIZE - 1, CELL_SIZE - 1))
                    pygame.draw.rect(self.screen, WHITE,
                                   (GRID_OFFSET_X + c * CELL_SIZE, GRID_OFFSET_Y + r * CELL_SIZE,
                                    CELL_SIZE - 1, CELL_SIZE - 1), 1)
        
    def draw_piece(self, piece, x, y):
        for r, row in enumerate(piece.shape):
            for c, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, piece.color,
                                   (GRID_OFFSET_X + (x + c) * CELL_SIZE, GRID_OFFSET_Y + (y + r) * CELL_SIZE,
                                    CELL_SIZE - 1, CELL_SIZE - 1))
                    pygame.draw.rect(self.screen, WHITE,
                                   (GRID_OFFSET_X + (x + c) * CELL_SIZE, GRID_OFFSET_Y + (y + r) * CELL_SIZE,
                                    CELL_SIZE - 1, CELL_SIZE - 1), 1)
                    
    def draw_current_piece(self):
        self.draw_piece(self.current_piece, self.current_piece.x, self.current_piece.y)
        
    def draw_next_piece(self):
        next_text = self.small_font.render("NEXT:", True, WHITE)
        self.screen.blit(next_text, (GRID_OFFSET_X + GRID_WIDTH * CELL_SIZE + 20, GRID_OFFSET_Y))
        
        # Draw the next piece in a box
        box_x = GRID_OFFSET_X + GRID_WIDTH * CELL_SIZE + 20
        box_y = GRID_OFFSET_Y + 40
        
        pygame.draw.rect(self.screen, GRAY, (box_x - 2, box_y - 2, 100, 100))
        
        # Draw next piece centered in the box
        if self.next_piece:
            shape = self.next_piece.shape
            shape_height = len(shape)
            shape_width = len(shape[0]) if shape else 0
            
            # Center the piece in the box
            offset_x = (100 - shape_width * CELL_SIZE) // 2
            offset_y = (100 - shape_height * CELL_SIZE) // 2
            
            for r, row in enumerate(shape):
                for c, cell in enumerate(row):
                    if cell:
                        pygame.draw.rect(self.screen, self.next_piece.color,
                                       (box_x + offset_x + c * CELL_SIZE, box_y + offset_y + r * CELL_SIZE,
                                        CELL_SIZE - 1, CELL_SIZE - 1))
                        pygame.draw.rect(self.screen, WHITE,
                                       (box_x + offset_x + c * CELL_SIZE, box_y + offset_y + r * CELL_SIZE,
                                        CELL_SIZE - 1, CELL_SIZE - 1), 1)
        
    def draw_ui(self):
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (GRID_OFFSET_X + GRID_WIDTH * CELL_SIZE + 20, GRID_OFFSET_Y + 150))
        
        # Draw level
        level_text = self.font.render(f"Level: {self.level}", True, WHITE)
        self.screen.blit(level_text, (GRID_OFFSET_X + GRID_WIDTH * CELL_SIZE + 20, GRID_OFFSET_Y + 200))
        
        # Draw lines cleared
        lines_text = self.font.render(f"Lines: {self.lines_cleared}", True, WHITE)
        self.screen.blit(lines_text, (GRID_OFFSET_X + GRID_WIDTH * CELL_SIZE + 20, GRID_OFFSET_Y + 250))
        
        # Draw controls
        controls_y = GRID_OFFSET_Y + 350
        controls = [
            "CONTROLS:",
            "← → : Move",
            "↑ : Rotate",
            "↓ : Soft Drop",
            "SPACE : Hard Drop",
            "R : Restart",
            "ESC : Quit"
        ]
        
        for i, text in enumerate(controls):
            ctrl_text = self.small_font.render(text, True, WHITE)
            self.screen.blit(ctrl_text, (GRID_OFFSET_X + GRID_WIDTH * CELL_SIZE + 20, controls_y + i * 30))
            
        # Draw game over message
        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))
            
            game_over_text = self.font.render("GAME OVER", True, RED)
            restart_text = self.small_font.render("Press R to Restart", True, WHITE)
            
            self.screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, 
                                            SCREEN_HEIGHT // 2 - 30))
            self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 
                                          SCREEN_HEIGHT // 2 + 20))
        
    def run(self):
        running = True
        while running:
            delta_time = self.clock.tick(60) / 1000.0  # Convert milliseconds to seconds
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        self.reset_game()
                    elif not self.game_over:
                        if event.key == pygame.K_LEFT:
                            self.move(-1, 0)
                        elif event.key == pygame.K_RIGHT:
                            self.move(1, 0)
                        elif event.key == pygame.K_DOWN:
                            self.move(0, 1)
                        elif event.key == pygame.K_UP:
                            self.rotate_piece()
                        elif event.key == pygame.K_SPACE:
                            self.drop()
                            
            self.update(delta_time)
            
            # Draw everything
            self.screen.fill(BLACK)
            self.draw_grid()
            self.draw_current_piece()
            self.draw_next_piece()
            self.draw_ui()
            
            pygame.display.flip()
            
        pygame.quit()
        sys.exit()

# Main function
if __name__ == "__main__":
    game = TetrisGame()
    game.run()