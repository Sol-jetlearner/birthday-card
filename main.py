import pygame
import time
pygame.init()
WIDTH=600
HEIGHT=600
output_screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("birthday card")
running= True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            runnning= False
    pygame.display.update()


    img= pygame.image.load("birthdaycard\\birthday1.jpg")
    image= pygame.transform.scale(img,(600,600))
    font=pygame.font.SysFont("Times New Roman",75)
    text=font.render("Happy",True,(255,0,0),"yellow")
    text2=font.render("Birthday",True,(255,0,0))
    output_screen.fill((255,255,255))
    output_screen.blit(image,(0,0))

    output_screen.blit(text,(200,180))
    output_screen.blit(text2,(200,250))
    pygame.display.update()
    time.sleep(2)

    #uploading second image

    img= pygame.image.load("birthdaycard\\birthday2.jpg")
    image= pygame.transform.scale(img,(600,600))
    font=pygame.font.SysFont("Times New Roman",75)
    text=font.render("I hope",True,(0,0,255))
    text2=font.render("you have",True,(0,0,255))
    text3=font.render("a good day",True,(0,0,255))
    output_screen.fill((255,255,255))
    output_screen.blit(image,(0,0))

    output_screen.blit(text,(200,180))
    output_screen.blit(text2,(200,250))
    output_screen.blit(text3,(200,320))
    pygame.display.update()
    time.sleep(2)


    #uploading third image

    img= pygame.image.load("birthdaycard\\birthday3.jpg")
    image= pygame.transform.scale(img,(600,600))
    font=pygame.font.SysFont("Times New Roman",75)
    text=font.render("From",True,(0,255,0))
    text2=font.render("Sol",True,(0,255,0))
    output_screen.fill((255,255,255))
    output_screen.blit(image,(0,0))

    output_screen.blit(text,(200,180))
    output_screen.blit(text2,(200,250))
    pygame.display.update()
    time.sleep(2)