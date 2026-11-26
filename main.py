from pygame import *
from random import randint
from time import sleep

num = randint(0, 1)
win_1 = 0
win_2 = 0

window = display.set_mode((700, 700))
display.set_caption("PinPong")
clock = time.Clock()
mixer.init()
kick = mixer.Sound("kick.mp3")

def Restart():
    ball.rect.x = 350
    ball.rect.y = 350
    ball.y = False
    racket1.rect.x = 50
    racket1.rect.y = 350
    racket2.rect.x = 600
    racket2.rect.y = 350
    num = randint(0, 1)

class GameSprite(sprite.Sprite):
    def __init__(self, image_name, speed, recx, recy, w, h):
        super().__init__()
        self.image = transform.scale(image.load(image_name), (w, h))
        self.rect = self.image.get_rect()
        self.speed = speed
        self.rect.x = recx
        self.rect.y = recy
    def show(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Ball(GameSprite):
    def __init__(self, image_name, speed, recx, recy, w, h, speed_y):
        super().__init__(image_name, speed, recx, recy, w, h)
        self.y = False
        self.speed_y = speed_y
    def move(self):
        global win_1
        global win_2
        global num
        if num == 0:
            self.rect.x -= self.speed
            if self.rect.x <= 25:
                win_2+=1
                num = 1
                Restart()
        elif num == 1:
            self.rect.x += self.speed
            if self.rect.x >= 675:
                win_1+=1
                num = 0
                Restart()
        if self.y:
            if self.rect.y <= 0 or self.rect.y >= 700:
                self.speed_y*=-1
            self.rect.y += self.speed_y
class Wall1(GameSprite):
    def __init__(self, image_name, speed, recx, recy, w, h):
        super().__init__(image_name, speed, recx, recy, w, h)
    def move(self):
        key_press = key.get_pressed()
        if key_press[K_w]:
            if self.rect.y >=0:
                self.rect.y -= self.speed
        if key_press[K_s]:
            if self.rect.y <= 500:
                self.rect.y += self.speed
class Wall2(GameSprite):
    def __init__(self, image_name, speed, recx, recy, w, h):
        super().__init__(image_name, speed, recx, recy, w, h)
    def move(self):
        key_press = key.get_pressed()
        if key_press[K_UP]:
            if self.rect.y >=0:
                self.rect.y -= self.speed
        if key_press[K_DOWN]:
            if self.rect.y <= 500:
                self.rect.y += self.speed
background = transform.scale(image.load("sky.jpg"), (700, 700))

ball = Ball("ball.png", 10, 350, 350, 50, 30, 5)
racket1 = Wall1("tennis_racket.png", 7, 50, 350, 140, 200)
racket2 = Wall2("tennis_racket.png", 7, 600, 350, 140, 200)

font.init()

count_font = font.SysFont("Arial", 50)

win_win = count_font.render(str(win_1)+":"+str(win_2), True, (0, 0, 0))

win_font = font.SysFont("Arial", 70)

player1_win = win_font.render("Player 1 WIN!", True, (255, 255, 0))

player2_win = win_font.render("Player 2 WIN!", True, (255, 255, 0))

game = True

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if win_1 < 10 and win_2 <10:
        win_win = count_font.render(str(win_1)+":"+str(win_2), True, (0, 0, 0))
        window.blit(background, (0, 0))
        window.blit(win_win, (330, 20))
        ball.show()
        ball.move()
        racket1.show()
        racket1.move()
        racket2.show()
        racket2.move()
        if sprite.collide_rect(racket1, ball):
            ball.y = True
            if num == 0:
                num = 1
            elif num == 1:
                num = 0
            kick.play()
        if sprite.collide_rect(racket2, ball):
            ball.y = True
            if num == 0:
                num = 1
            elif num == 1:
                num = 0
            kick.play()
        clock.tick(60)
        display.update()
    elif win_1 == 10:
        win_win = count_font.render(str(win_1)+":"+str(win_2), True, (0, 0, 0))
        window.blit(background, (0, 0))
        window.blit(win_win, (330, 20))
        player1_win = win_font.render("Player 1 WIN!", True, (255, 255, 0))
        window.blit(player1_win, (150, 350))
        clock.tick(60)
        display.update()
    elif win_2 == 10:
        win_win = count_font.render(str(win_1)+":"+str(win_2), True, (0, 0, 0))
        window.blit(background, (0, 0))
        window.blit(win_win, (330, 20))
        player2_win = win_font.render("Player 2 WIN!", True, (255, 255, 0))
        window.blit(player2_win, (150, 350))
        clock.tick(60)
        display.update()
