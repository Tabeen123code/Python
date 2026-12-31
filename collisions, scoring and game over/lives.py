import random
import pygame

WIDTH, HEIGHT = 600, 400

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch It")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

big_font = pygame.font.Font(None, 72)

basket = pygame.Rect(WIDTH // 2 - 45, HEIGHT - 40, 90, 20)
apple = pygame.Rect(0, 0, 28, 28)
score = 0

lives = 3
speed = 5
state = "playing"

def reset_apple():
    apple.x = random.randint(0, WIDTH - apple.width)
    apple.y = apple.height

reset_apple()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and state == "GAME OVER":
                score = 0
                speed = 5
                lives = 3
                basket.x = WIDTH // 2 - basket.width // 2
                reset_apple()
                state = "playing"

    screen.fill((200, 235, 255))

    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            basket.x -= 8
        if keys[pygame.K_RIGHT]:
            basket.x += 8
        basket.x = max(0, min(basket.x , WIDTH - basket.width))

        apple.y += int(speed)

        if basket.colliderect(apple):
            score += 1
            speed += 0.3
            reset_apple()
        elif apple.top > HEIGHT:
            lives -= 1
            reset_apple()

            if lives == 0:
                state = "GAME OVER"

        pygame.draw.rect(screen, (189, 90, 48), basket)
        pygame.draw.ellipse(screen, (220, 30, 30), apple)
        screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 10))
        screen.blit(font.render(f"Lives: {lives}", True, (0, 0, 0)), (480, 10))

    else:
        text = big_font.render("GAME OVER", True, (220, 30, 30))
        screen.blit(text, text.get_rect(center=(300, 140)))

        text = big_font.render("FINAL SCORE", True, (0, 0, 0))
        screen.blit(text, text.get_rect(center=(300, 120)))

        text = big_font.render("Press R to restart", True, (0, 0, 0))
        screen.blit(text, text.get_rect(center=(300, 260)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()