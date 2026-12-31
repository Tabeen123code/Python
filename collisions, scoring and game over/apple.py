import random
import pygame

WIDTH, HEIGHT = 600, 400

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch It")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

basket = pygame.Rect(WIDTH // 2 - 45, HEIGHT - 40, 90, 20)
apple = pygame.Rect(0, 0, 28, 28)
score = 0

def reset_apple():
    apple.x = random.randint(0, WIDTH - apple.width)
    apple.y = apple.height

reset_apple()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        basket.x -= 8
    if keys[pygame.K_RIGHT]:
        basket.x += 8
    basket.x = max(0, min(basket.x , WIDTH - basket.width))

    apple.y += 5
    if basket.colliderect(apple):
        score += 1
        reset_apple()
    if apple.top > HEIGHT:
        reset_apple()

    screen.fill((200, 235, 255))
    pygame.draw.rect(screen, (189, 90, 48), basket)
    pygame.draw.ellipse(screen, (220, 30, 30), apple)
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()