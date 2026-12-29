import pygame

WIDTH, HEIGHT = 600, 400
SIZE = 50

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ARENA speed - 5")
clock = pygame.time.Clock()

x, y = 275, 175
speed = 5
color = (255, 255, 255)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            speed = 10 if speed == 5 else 5
            pygame.display.set_caption(f"ARENA speed - {speed}")

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        x -= speed
        colour = (255, 80, 80)
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            x += speed
            colour = (80, 255, 80)
    if keys[pygame.K_UP] or keys[pygame.K_w]:
            y -= speed
            colour = (80, 160, 255)
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            y += speed
            colour = (255, 230, 0)

    x = max(0, min(x, WIDTH - SIZE))
    y = max(0, min(y, HEIGHT - SIZE))
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (90, 90, 90), (0, 0, WIDTH, HEIGHT), 6)
    pygame.draw.rect(screen, color, (x, y, SIZE, SIZE))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()