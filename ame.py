import pygame
import time
pygame.init()
OBSTACLES = ["C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/ChatGPT Image Jun 13, 2026, 05_51_17 PM.png",]

frps = 0
input = input("Please select a level: Level 1; Level 2; Level 3; Level 4.")
if input == "Level 1":
    frps = 260
elif input == "Level 2":
    frps = 280
elif input == "Level 3":
    frps = 300
elif input == "Level 4":
    frps = 350
clock = pygame.time.Clock() 
x = 0

Screen = pygame.display.set_mode((1250,500))
pygame.display.set_caption("2D Subway Surfers")
time.sleep(2)
pygame.display.update()

#BG = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/Copilot_20260613_104104.png")
#CH = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/ChatGPT_Image_Jun_13__2026__03_55_59_PM-removebg-preview.png")
#CH = pygame.transform.scale(CH,(360,290))
pygame.display.update()
#def img_add():
    #Screen.blit(CH,(200,130))



    #pygame.display.update()
class Player(pygame.sprite.Sprite):
     def __init__(self,CH):
         super().__init__()
         self.image = CH
         self.rect = self.image.get_rect()
         self.is_jumping = False
         self.jump_speed = -18
         self.gravity = 1
         self.velocity_y = 0
     def update(self,keys):
         if keys[pygame.K_SPACE] and self.is_jumping == False:
            self.is_jumping = True
            self.velocity_y = self.jump_speed
         if self.is_jumping:
            self.rect.y += self.velocity_y
            self.velocity_y += self.gravity
            if self.rect.y >= 350:
                self.rect.y = 350
                self.is_jumping = False
BG = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/Copilot_20260613_104104.png")
CH = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/ChatGPT_Image_Jun_13__2026__03_55_59_PM-removebg-preview.png")
CH = pygame.transform.scale(CH, (360, 290))

player = Player(CH)

all_sprites = pygame.sprite.Group()
all_sprites.add(player)




























































































































































while(1):
    clock.tick(frps)
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
        #if i.type == pygame.KEYDOWN:
            #if i.key == pygame.K_SPACE:

    x = x - 2
    if x == -350:
        x = 0
    Screen.blit(BG,(x,-240))
    keys = pygame.key.get_pressed()
    print(keys)
    all_sprites.update(keys)
    all_sprites.draw(Screen)
    
    
    pygame.display.update()