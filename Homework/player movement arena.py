import pygame

WIDTH, HEIGHT = 600, 400
SIZE = 50

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Player Arena")
clock = pygame.time.Clock()

x, y = 275, 175
speed = 5
boost = False
colour = (255, 255, 255)
teleports = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                boost = not boost

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mx, my = event.pos
                x = mx - SIZE // 2
                y = my - SIZE // 2
                x = max(0, min(x, WIDTH - SIZE))
                y = max(0, min(y, HEIGHT - SIZE))
                teleports += 1

    keys = pygame.key.get_pressed()
    current_speed = speed * 2 if boost else speed
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        x -= current_speed
        colour = (255, 80, 80)
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        x += current_speed
        colour = (80, 255, 80)
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        y -= current_speed
        colour = (80, 160, 255)
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        y += current_speed
        colour = (255, 230, 0)
    x = max(0, min(x, WIDTH - SIZE))
    y = max(0, min(y, HEIGHT - SIZE))

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (90, 90, 90), (0, 0, WIDTH, HEIGHT), 6)
    mx, my = pygame.mouse.get_pos()
    pygame.draw.circle(screen, (255, 255, 0), (mx, my), 5)
    pygame.draw.rect(screen, colour, (x, y, SIZE, SIZE))
    pygame.display.set_caption(f"Player Arena | Speed: {current_speed} | Teleports: {teleports}")
    pygame.display.flip()
    clock.tick(60)

pygame.quit()