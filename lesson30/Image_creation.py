import pygame

pygame.init()

Width=500
Height=500
screen=pygame.display.set_mode(Width,Height)

pygame.display.set_caption("Wildlife Information")
background_image=pygame.transform.scale(pygame.image.load("Background.png").convert(),(Width,Height)),pygame.color('White')

wildlife_image=pygame.tranform.scale(pygame.image.load("Tiger.png").convert_alfa(),(250,250))
wildlife_rect=wildlife_image.get_rect(center=(Width//2,(Height//2)-30))

heading=pygame.font.Font(None,42)
sub=pygame.font.Font(None,32)

heading_text=heading.render("Tiger facts", True ,pygame.Color("Black"))
heading_rect=heading_text.get_rect(center=(Width//2,45))

fact_text=pygame.font.render("Tiger has teeth that can pierce through very hard objects",True,pygame.Colour("Black"))
fact_rect=fact_text.get_rect(center=(Width//2,420))

def game_loop():
    clock=pygame.time.Clock()

done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True

screen.blit(background_image,(0,0))
screen.blit(wildlife_image,wildlife_rect)
screen.blit(heading_text,heading_rect)
screen.blit(fact_text,fact_rect)

pygame.display.flip()

pygame.clock.tick(30)

pygame.quit

if __name__=="__main__":
    game_loop
