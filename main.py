#MODULES-------------------------------------------------------------------------------

import asyncio
import pygame
import random

pygame.init()
pygame.font.init()

from config import ACCELERATION, START_VELOCITY, PIPE_SPEED

#VARIABLES------------------------------------------------------------------------------

screen = pygame.display.set_mode((1500, 775))
running = True
clock = pygame.time.Clock()

bird = pygame.image.load("images/ghost.png").convert_alpha()
background = pygame.image.load("images/background.jpg").convert()
p1 = pygame.image.load("images/down_pipe_pink.png").convert_alpha()
p2 = pygame.image.load("images/down_pipe_pink.png").convert_alpha()
p3 = pygame.image.load("images/up_pipe_pink.png").convert_alpha()
p4 = pygame.image.load("images/up_pipe_pink.png").convert_alpha()

X = 600
Y = 350
velocity = 0
acceleration = ACCELERATION
time = 0
direction = 0
score = -1
font = pygame.font.Font(None, 128)
header_font = pygame.font.SysFont("sans-serif", 150, bold=True)
button_font = pygame.font.SysFont("sans-serif", 72, bold=True)

firstx = 2300
firsty = 0
secondx = 1500
secondy = 0

game_active = True

#DEFINITION FUNCTIONS------------------------------------------------------------------------

def position_check():
    global Y, game_active
    if Y > 760:
        game_active = False


def set_up():
    global time, velocity
    time = 0
    velocity = START_VELOCITY


def up_check():
    global time, velocity, acceleration, Y, direction
    if velocity <= 0:
        direction = 0
        time = 0
        velocity = 0


def up():
    global time, velocity, acceleration, Y
    time = time + 1
    velocity = velocity - acceleration * time
    Y = Y - velocity


def down():
    global time, velocity, acceleration, Y
    time = time + 1
    velocity = velocity + acceleration * time
    Y = Y + velocity


def gap_first():
    global firsty
    firsty = random.randint(-680, -230)


def gap_second():
    global secondy
    secondy = random.randint(-680, -230)


def print_pipes():
    global p1, p2, p3, p4, firstx, firsty, secondx, secondy
    screen.blit(p1, (firstx, firsty))
    screen.blit(p3, (firstx, firsty + 890))
    screen.blit(p2, (secondx, secondy))
    screen.blit(p4, (secondx, secondy + 890))


def move_pipes():
    global firstx, secondx
    firstx = firstx - PIPE_SPEED
    secondx = secondx - PIPE_SPEED


def check_pipes():
    global firstx, secondx
    if firstx < -150:
        firstx = 1500
    if secondx < -150:
        secondx = 1500


def score_counter():
    global score, firstx, secondx
    if firstx == 1500 or secondx == 1500:
        score = score + 1


def collide():
    global X, Y, game_active
    bird_rect = pygame.Rect(X, Y, bird.get_width(), bird.get_height())
    p1_rect = pygame.Rect(firstx, firsty, p1.get_width(), p1.get_height())
    p2_rect = pygame.Rect(secondx, secondy, p2.get_width(), p2.get_height())
    p3_rect = pygame.Rect(firstx, firsty + 920, p3.get_width(), p3.get_height())
    p4_rect = pygame.Rect(secondx, secondy + 920, p4.get_width(), p4.get_height())

    if bird_rect.colliderect(p1_rect) or bird_rect.colliderect(p3_rect) or bird_rect.colliderect(p2_rect) or bird_rect.colliderect(p4_rect):
        game_active = False


def reset_game():
    global X, Y, velocity, acceleration, time, direction, score, firstx, firsty, secondx, secondy, game_active
    X = 600
    Y = 350
    velocity = 0
    acceleration = ACCELERATION
    time = 0
    direction = 0
    score = -1
    firstx = 2300
    firsty = 0
    secondx = 1500
    secondy = 0
    gap_first()
    gap_second()
    game_active = True


#LOOP-----------------------------------------------------------------------------------

gap_first()
gap_second()

async def main():
    global running, direction

    while running:
        screen.blit(background, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if game_active:
                    direction = 1
                    set_up()
                elif event.key == pygame.K_RETURN:
                    reset_game()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_active:
                restart_button = pygame.Rect(550, 470, 400, 90)
                if restart_button.collidepoint(event.pos):
                    reset_game()

        if game_active:
            score_counter()

            if direction == 0:
                down()
            else:
                up()
                up_check()

            position_check()
            move_pipes()
            screen.blit(bird, (X, Y))
            print_pipes()

            score_text = font.render(f"{score}", True, (255, 255, 255))
            screen.blit(score_text, (1400, 50))

            check_pipes()
            collide()
        else:
            overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))

            lose_text = header_font.render("You Lose! (Loser)", True, (255, 255, 255))
            screen.blit(lose_text, (screen.get_width() // 2 - lose_text.get_width() // 2, 160))

            score_text = button_font.render(f"Score: {score}", True, (255, 255, 255))
            screen.blit(score_text, (screen.get_width() // 2 - score_text.get_width() // 2, 360))

            restart_button = pygame.Rect(550, 470, 400, 90)
            pygame.draw.rect(screen, (255, 255, 255), restart_button, border_radius=16)
            button_text = button_font.render("Restart", True, (0, 0, 0))
            screen.blit(button_text, (restart_button.centerx - button_text.get_width() // 2, restart_button.centery - button_text.get_height() // 2))

        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())
