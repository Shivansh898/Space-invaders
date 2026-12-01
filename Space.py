import pygame
pygame.init()
WIDTH = 1200
HEIGHT = 800
screen = pygame.display.set_mode((WIDTH,HEIGHT))
bg = pygame.image.load("Space Invaders/images/space.png")
red = pygame.image.load("Space Invaders/images/spaceship_red.png")
red = pygame.transform.scale(red,(100,100))
red = pygame.transform.rotate(red,90)
yellow = pygame.image.load("Space Invaders/images/spaceship_yellow.png")
yellow = pygame.transform.scale(yellow,(100,100))
yellow = pygame.transform.rotate(yellow,270)
border = pygame.Rect(600,0,20,900)
red_rect = pygame.Rect(200,500,100,100)
yellow_rect = pygame.Rect(1000,500,100,100)
def move_red():
    if key_pressed[pygame.K_w] and red_rect.y >= 0:
        red_rect.y -= 1
    elif key_pressed[pygame.K_a] and red_rect.x >= 0:
        red_rect.x -= 1
    elif key_pressed[pygame.K_s] and red_rect.y <= 700:
        red_rect.y += 1
    elif key_pressed[pygame.K_d] and red_rect.x <= 500:
        red_rect.x += 1
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    key_pressed = pygame.key.get_pressed()
    move_red()
    screen.blit(bg,(0,0))
    screen.blit(red,red_rect)
    screen.blit(yellow,yellow_rect)
    pygame.draw.rect(screen,"black",border)
    pygame.display.update()
    pygame.display.update()
    
