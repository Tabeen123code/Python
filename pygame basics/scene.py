import pygame

pygame.init()
screen = pygame.display.set_mode((599, 398))
pygame.display.set_caption("My Scene")
clock = pygame.time.Clock()

SKY = (135, 206, 235)
GRASS = (34, 160, 107)
SUN = (255, 220, 0)
TRUNK = (120, 72, 30)
LEAVES = (20, 110, 40)
WHITE = (255, 255, 255)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(SKY)
    pygame.draw.rect(screen, GRASS, (0, 300, 599, 98))
    pygame.draw.circle(screen, SUN, (81, 81), 44)
    pygame.draw.rect(screen, TRUNK, (403, 200, 29, 100))
    pygame.draw.circle(screen, LEAVES, (417, 170), 60)
    pygame.draw.ellipse(screen, WHITE, (200, 60, 110, 50))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()