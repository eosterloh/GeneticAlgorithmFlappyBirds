import pygame
import time
import random
import neat
"""
from sklearn-genetic import  GA
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
"""
pygame.init()

height = 300
width = 500
MAX_SPEED = 5
gapheight = 50
screen = pygame.display.set_mode((width, height))
genome_id, genome = enumerate(genomes)
gapdistance = 75
global time
time = 0
score = 0
totalgenerations = 100
copiespergeneration = 10
net = neat.nn.feed_forward.FeedForwardNetwork()
genome.fitness = 0


class Bird():

    def __init__(self, radius =10, col = (0,0,0)):
        self.y = height/2
        self.x = 30
        self.vy = 0
        self.r = radius
        self.color = col
    def jump(self):
        self.vy -= 4

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            self.color,
            (self.x, self.y),
            self.r
        )

    def update(self):#ADD DIFICULTU SLIDER
        self.y += self.vy
        self.vy += .10
        if self.vy <= -MAX_SPEED:
            self.vy = -5
        if self.vy >= MAX_SPEED:
            self.vy = 5

class Pillars():

    def __init__(self, col = (0,0,0)):
        self.y = height/2
        self.x = 30
        self.vy = 0
        self.color = col
        self.bottopval = random.randint(75,225)
        self.rectwidth = 20
        self.leftincrementer = 0
        self.left = width
    def draw(self, screen):
        recttop = pygame.draw.rect(screen, self.color, (self.left, 0, self.rectwidth,self.bottopval-gapdistance))
        rectbottom = pygame.draw.rect(screen,self.color,(self.left, self.bottopval, self.rectwidth, height-(self.bottopval-gapdistance)))
        return()
    def update(self):#ADD DIFICULTU SLIDER
        self.left -= 1
    def locx(self):
        return self.left
    def bottomval(self):
        return self.bottopval
    def gapdistance(self):
        return gapdistance



def postcollision():
    global score
    genome.fitness = score
    for pillar in pillars:
        pillars.remove(pillar)
    score = 0

    pygame.time.wait(2500)


def birdjumper():

    output = net.activate((bird.y, abs(bird.y - pipes[0].top_height), abs(bird.y - pipes[0].bottom_height)))
    if output[0] > 0.5:  # Jump if output > 0.5
        return True
    else:
        return False

def getClosestPillar():
    championpillar = pillars[0]
    for pillar in pillars:
        if abs(pillar.locx() - 30)  < abs(championpillar.locx()-30):
            championpillar = pillar
    return championpillar

def collisionchecks(pillar, bird):
    #check left value using self.left and make sure it is on top rects y value and Pythag for circle location
    if pillar.locx() <= bird.x+bird.r and pillar.locx() >= bird.x-bird.r and pillar.bottomval() <=bird.y+bird.r:
        print(bird.y)
        return True
    #check left value using self.left and make sure it is on bottom rects y value
    elif pillar.locx() <= bird.x+bird.r and pillar.locx() >= bird.x-bird.r and pillar.bottomval()-pillar.gapdistance() >=bird.y-bird.r:
        return True
    ###check top value of top rect using self.bottopval and use the birds location using r
    ###check bottom value of top rect using self.bottopval-gapdistance birds location with r
    #check top and bottom of bird to see if it goes below the floor or over the ceiling
    elif bird.y+bird.r>= height or bird.y-bird.r<= 0:
        return True
    else:
        return False


bird1 = Bird()
pillars = []
pillar1 = Pillars()
pillars.append(pillar1)
screen.fill((255,255,255))


def pygame_loop():
    global score
    screen.fill((255,255,255))
    bird1.draw(screen)
    for pillar in pillars:
        pillar.draw(screen)
    if birdjumper() == True:
        bird1.jump()

    for ev in pygame.event.get():
        #eventually this we be replaced with a ML checker function
        """
        if ev.type == pygame.MOUSEBUTTONDOWN:
            bird1.jump()
        """
        if ev.type == pygame.QUIT:
            pygame.display.quit()
            pygame.quit()
            quit()
            done = True

    bird1.update()

    for pillar in pillars:
        pillar.update()
    for pillar in pillars:
        if pillar.locx() <= -100:
            pillars.remove(pillar)
            print(len(pillars))
        if pillar.locx() == 20:
            score += 1


    print(score,generationcount)

    pygame.display.flip()
    pygame.time.Clock().tick(60)



ticks = 0
score = 0
broke = True
done =False
def mainloop():
    global ticks
    global score
    global broke
    while not done:
        pygame_loop()
        if collisionchecks(getClosestPillar(), bird1):
            postcollision()
            break
        ticks += 1
        if ticks >= 150:
            pillari = Pillars()
            pillars.append(pillari)
            ticks = 0
mainloop()
for i in range(totalgenerations):
    bird1 = Bird()
    pillars = []
    pillar1 = Pillars()
    pillars.append(pillar1)
    screen.fill((255,255,255))
    mainloop()
pygame.display.quit()
pygame.quit()
