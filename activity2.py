import pygame

pygame.init()
scr_width = 500
scr_length = 500
screen = pygame.display.set_mode((scr_width, scr_length))
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    
    pygame.draw.circle(screen, (255, 255, 255), center = (scr_width // 2, scr_length // 2 + 110), radius = 100)
    
    pygame.draw.circle(screen, (255, 255, 255), center = (scr_width // 2, scr_length // 2 - 110), radius = 100, width = 5)
    
    pygame.display.flip()