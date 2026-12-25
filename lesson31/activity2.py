import pygame

pygame.init()

screen=pygame.display.set_mode(400,400)

screen.fill(255,255,255)

GREEN=(0,255,0)
BLUE=(0,0,255)

pygame.draw.circle(screen,GREEN,(300,300),50)
pygame.draw.circle(screen,BLUE,(300,300),50,3)

pygame.display.flip()

done=False
while done:
    for event in pygame.even.get():
        if event.type == pygame.QUIT:
            done=True

pygame.quit()

