import random
import pygame

WIDTH, HEIGHT = 600, 400
SIZE = 20

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Make it Rain")
clock = pygame.time.Clock()

drop_x = -SIZE
drop_y = -SIZE
speed = random.randint(3, 7)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    drop_y += speed
    if drop_y > HEIGHT:
        drop_y = -SIZE
        drop_x = random.randint(0, WIDTH - SIZE)
        speed = random.randint(3, 7)

    screen.fill((40, 40, 70))
    pygame.draw.ellipse(screen, (80, 170, 255), (drop_x, drop_y, SIZE, SIZE + 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()