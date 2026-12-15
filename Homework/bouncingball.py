import random
import pygame

WIDTH, HEIGHT = 600, 400
RADIUS = 30
RADIUS2 = 20

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball Demo")
clock = pygame.time.Clock()

def random_color():
    return (
        random.randint(50, 255),
        random.randint(50, 255),
        random.randint(50, 255)
    )

x, y = 200, 150
speed_x, speed_y = 5, 4
colour = random_color()

x2, y2 = 400, 250
speed_x2, speed_y2 = -4, 3
colour2 = random_color()

bounces = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    old_x, old_y = x, y
    old_x2, old_y2 = x2, y2

    x += speed_x
    y += speed_y

    hit = False

    if x - RADIUS <= 0 or x + RADIUS >= WIDTH:
        speed_x = -speed_x
        x = max(RADIUS, min(x, WIDTH - RADIUS))
        hit = True

    if y - RADIUS <= 0 or y + RADIUS >= HEIGHT:
        speed_y = -speed_y
        y = max(RADIUS, min(y, HEIGHT - RADIUS))
        hit = True

    if hit:
        colour = random_color()
        bounces += 1

    x2 += speed_x2
    y2 += speed_y2

    hit2 = False

    if x2 - RADIUS2 <= 0 or x2 + RADIUS2 >= WIDTH:
        speed_x2 = -speed_x2
        x2 = max(RADIUS2, min(x2, WIDTH - RADIUS2))
        hit2 = True

    if y2 - RADIUS2 <= 0 or y2 + RADIUS2 >= HEIGHT:
        speed_y2 = -speed_y2
        y2 = max(RADIUS2, min(y2, HEIGHT - RADIUS2))
        hit2 = True

    if hit2:
        colour2 = random_color()
        bounces += 1

    screen.fill((10, 10, 30))

    pygame.draw.circle(screen, colour, (old_x, old_y), 12)
    pygame.draw.circle(screen, colour2, (old_x2, old_y2), 8)

    pygame.draw.circle(screen, colour, (x, y), RADIUS)
    pygame.draw.circle(screen, colour2, (x2, y2), RADIUS2)

    pygame.display.set_caption(f"Bouncing Ball Demo | Bounces: {bounces}")
    pygame.display.flip()
    clock.tick(60)

pygame.quit()