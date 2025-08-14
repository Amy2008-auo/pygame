import pygame
pygame.init()
W,H=600,600
screen=pygame.display.set_mode((W,H))


class Rect:
    def __init__(self,x,y,w,h,c):
        self.xp=x
        self.yp=y
        self.w=w
        self.h=h
        self.c=c
        self.dim=(x,y,w,h)

    def draw(self):
        pygame.draw.rect(screen,self.c,self.dim)


r1=Rect(100,100,200,200,"pink")
r1.c="red"
while 1:
    r1.xp+=5
    r1.draw()
    pygame.display.update()