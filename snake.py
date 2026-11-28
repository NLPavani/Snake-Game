import pygame
import random
import sys

# -------------------- SETTINGS --------------------
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
FPS = 10

BACKGROUND = (25, 28, 35)
SNAKE_COLOR = (75, 200, 120)
HEAD_COLOR = (40, 235, 130)
FOOD_COLOR = (240, 90, 90)
TEXT_COLOR = (245, 245, 245)
GRID_COLOR = (38, 42, 50)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 25)
small_font = pygame.font.SysFont("arial", 18)


def draw_text(text, font_object, color, x, y, center=True):
    surface = font_object.render(text, True, color)
    rect = surface.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surface, rect)


def create_food(snake):
    """Choose an empty grid cell for the food."""
    while True:
        food = (
            random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE)
        )
        if food not in snake:
            return food


def reset_game():
    """Return the starting snake, direction, food and score."""
    snake = [(WIDTH // 2, HEIGHT // 2),
             (WIDTH // 2 - CELL_SIZE, HEIGHT // 2),
             (WIDTH // 2 - 2 * CELL_SIZE, HEIGHT // 2)]
    direction = (CELL_SIZE, 0)
    food = create_food(snake)
    score = 0
    return snake, direction, food, score


def draw_game(snake, food, score):
    screen.fill(BACKGROUND)

    # Subtle grid
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

    # Food
    pygame.draw.rect(
        screen, FOOD_COLOR,
        (food[0], food[1], CELL_SIZE, CELL_SIZE),
        border_radius=5
    )

    # Snake
    for index, segment in enumerate(snake):
        color = HEAD_COLOR if index == 0 else SNAKE_COLOR
        pygame.draw.rect(
            screen, color,
            (segment[0], segment[1], CELL_SIZE, CELL_SIZE),
            border_radius=5
        )

    draw_text(f"Score: {score}", font, TEXT_COLOR, 12, 10, center=False)
    pygame.display.flip()


def show_game_over(score):
    screen.fill(BACKGROUND)
    draw_text("GAME OVER", font, FOOD_COLOR, WIDTH // 2, HEIGHT // 2 - 45)
    draw_text(f"Your score: {score}", small_font, TEXT_COLOR,
              WIDTH // 2, HEIGHT // 2)
    draw_text("Press R to restart or Q to quit", small_font, TEXT_COLOR,
              WIDTH // 2, HEIGHT // 2 + 40)
    pygame.display.flip()


def main():
    snake, direction, food, score = reset_game()
    next_direction = direction
    game_over = False
    running = True

    while running:
        # -------- HANDLE KEYBOARD / WINDOW EVENTS --------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        snake, direction, food, score = reset_game()
                        next_direction = direction
                        game_over = False
                    elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        running = False
                else:
                    # Prevent the snake from reversing directly into itself.
                    if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                        next_direction = (0, -CELL_SIZE)
                    elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                        next_direction = (0, CELL_SIZE)
                    elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                        next_direction = (-CELL_SIZE, 0)
                    elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                        next_direction = (CELL_SIZE, 0)

        if not running:
            break

        if not game_over:
            direction = next_direction

            # Move the snake by adding a new head.
            head_x, head_y = snake[0]
            new_head = (head_x + direction[0], head_y + direction[1])

            # Check whether the new head hits a wall.
            hit_wall = (
                new_head[0] < 0 or new_head[0] >= WIDTH or
                new_head[1] < 0 or new_head[1] >= HEIGHT
            )

            # If food is not eaten, the tail moves away this turn.
            eating_food = new_head == food
            body_to_check = snake if eating_food else snake[:-1]
            hit_self = new_head in body_to_check

            if hit_wall or hit_self:
                game_over = True
            else:
                snake.insert(0, new_head)

                if eating_food:
                    score += 1
                    food = create_food(snake)
                else:
                    snake.pop()

                # Gradually increase the speed, with a sensible limit.
                current_fps = min(FPS + score // 5, 20)
                draw_game(snake, food, score)
                clock.tick(current_fps)
                continue

        if game_over:
            show_game_over(score)

        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
