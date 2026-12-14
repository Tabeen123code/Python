import random
import pygame

WIDTH, HEIGHT = 600, 400
RADIUS = 30

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

def random_color():
    return (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))

x, y = 200, 150
speed_x, speed_y = 5, 4
colour = random_color()
bounces = 0

running = True
while running:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    x += speed_x
    y += speed_y
    hit = False
    if x - RADIUS < 0 or x + RADIUS > WIDTH:
        speed_x = -speed_x
        hit = True
    if y - RADIUS < 0 or y + RADIUS > HEIGHT:
        speed_y = -speed_y
        hit = True
    if hit:
        colour = random_color()
        bounces += 1
        pygame.display.set_caption(f"Bounces: {bounces}")
    screen.fill((10, 10, 30))
    pygame.draw.circle(screen, colour, (x, y), RADIUS)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()