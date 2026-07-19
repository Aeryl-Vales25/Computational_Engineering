import pygame
import random
import sys

# ── Constants ──────────────────────────────────────────────────────────────────
CELL      = 20          # pixels per grid cell
COLS      = 30          # grid width
ROWS      = 25          # grid height
W, H      = COLS * CELL, ROWS * CELL
FPS_INIT  = 8           # starting speed

# Colours
BG        = (15,  15,  25)
GRID_COL  = (25,  25,  40)
HEAD_COL  = (80,  220, 120)
BODY_COL  = (40,  160,  80)
FOOD_COL  = (240,  80,  80)
TEXT_COL  = (220, 220, 220)
SCORE_COL = (80,  220, 120)
OVER_COL  = (240,  80,  80)

UP    = ( 0, -1)
DOWN  = ( 0,  1)
LEFT  = (-1,  0)
RIGHT = ( 1,  0)

# ── Helpers ───────────────────────────────────────────────────────────────────

def cell_rect(x, y):
    return pygame.Rect(x * CELL + 1, y * CELL + 1, CELL - 2, CELL - 2)

def random_food(snake):
    while True:
        pos = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
        if pos not in snake:
            return pos

def draw_grid(surf):
    for x in range(0, W, CELL):
        pygame.draw.line(surf, GRID_COL, (x, 0), (x, H))
    for y in range(0, H, CELL):
        pygame.draw.line(surf, GRID_COL, (0, y), (W, y))

def draw_snake(surf, snake):
    for i, seg in enumerate(snake):
        colour = HEAD_COL if i == 0 else BODY_COL
        rect   = cell_rect(*seg)
        pygame.draw.rect(surf, colour, rect, border_radius=4)
        if i == 0:                          # eyes
            ex = seg[0] * CELL + CELL // 2
            ey = seg[1] * CELL + CELL // 2
            pygame.draw.circle(surf, BG, (ex - 3, ey - 3), 2)
            pygame.draw.circle(surf, BG, (ex + 3, ey - 3), 2)

def draw_food(surf, food, tick):
    pulse = abs((tick % 30) - 15) / 15          # 0..1 pulsing factor
    r     = int(CELL // 2 - 2 + pulse * 3)
    cx    = food[0] * CELL + CELL // 2
    cy    = food[1] * CELL + CELL // 2
    pygame.draw.circle(surf, FOOD_COL, (cx, cy), r)

# ── Game state ────────────────────────────────────────────────────────────────

class Snake:
    def __init__(self):
        cx, cy  = COLS // 2, ROWS // 2
        self.body      = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = RIGHT
        self.next_dir  = RIGHT
        self.food      = random_food(set(self.body))
        self.score     = 0
        self.alive     = True
        self.grow      = False

    def steer(self, d):
        # Prevent 180° reversal
        if (d[0] + self.direction[0], d[1] + self.direction[1]) != (0, 0):
            self.next_dir = d

    def step(self):
        self.direction = self.next_dir
        hx, hy = self.body[0]
        nx, ny = hx + self.direction[0], hy + self.direction[1]

        # Wall collision
        if not (0 <= nx < COLS and 0 <= ny < ROWS):
            self.alive = False
            return

        new_head = (nx, ny)

        # Self collision
        if new_head in self.body:
            self.alive = False
            return

        self.body.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self.food = random_food(set(self.body))
        else:
            self.body.pop()

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("🐍  Snake")
    clock  = pygame.time.Clock()

    font_big   = pygame.font.SysFont("consolas", 48, bold=True)
    font_small = pygame.font.SysFont("consolas", 22)
    font_score = pygame.font.SysFont("consolas", 26, bold=True)

    game   = Snake()
    tick   = 0
    fps    = FPS_INIT
    paused = False

    while True:
        # ── Events ────────────────────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    pygame.quit(); sys.exit()

                if not game.alive:
                    if event.key == pygame.K_r:
                        game  = Snake()
                        tick  = 0
                        fps   = FPS_INIT
                    continue

                if event.key == pygame.K_p:
                    paused = not paused

                if not paused:
                    if event.key in (pygame.K_UP,    pygame.K_w): game.steer(UP)
                    if event.key in (pygame.K_DOWN,  pygame.K_s): game.steer(DOWN)
                    if event.key in (pygame.K_LEFT,  pygame.K_a): game.steer(LEFT)
                    if event.key in (pygame.K_RIGHT, pygame.K_d): game.steer(RIGHT)

        # ── Update ────────────────────────────────────────────────────────────
        if game.alive and not paused:
            game.step()
            tick += 1
            # Speed up every 50 points
            fps = FPS_INIT + game.score // 50

        # ── Draw ──────────────────────────────────────────────────────────────
        screen.fill(BG)
        draw_grid(screen)
        draw_food(screen, game.food, tick)
        draw_snake(screen, game.body)

        # HUD
        score_surf = font_score.render(f"Score: {game.score}   Length: {len(game.body)}", True, SCORE_COL)
        screen.blit(score_surf, (8, 6))

        # Overlays
        if not game.alive:
            overlay = pygame.Surface((W, H), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            screen.blit(overlay, (0, 0))
            go   = font_big.render("GAME OVER", True, OVER_COL)
            sc   = font_small.render(f"Final score: {game.score}", True, TEXT_COL)
            rst  = font_small.render("Press  R  to restart", True, TEXT_COL)
            screen.blit(go,  go.get_rect(center=(W // 2, H // 2 - 50)))
            screen.blit(sc,  sc.get_rect(center=(W // 2, H // 2 + 10)))
            screen.blit(rst, rst.get_rect(center=(W // 2, H // 2 + 45)))

        elif paused:
            p = font_big.render("PAUSED", True, TEXT_COL)
            screen.blit(p, p.get_rect(center=(W // 2, H // 2)))

        pygame.display.flip()
        clock.tick(fps)

if __name__ == "__main__":
    main()
