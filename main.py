import asyncio
import pygame
import random
import math

pygame.init()
random.seed()

WIDTH = 960
HEIGHT = 720

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Different Sorts")

clock = pygame.time.Clock()
font2 = pygame.font.SysFont(None, 40)

display = font2.render("", True, (255, 255, 255)).convert_alpha()
alpha = 255

current_list = [i+random.randint(-5, 5) for i in range(100)]
slide = "scroll"
scroll = 0

def draw_lists():
    buffer = 80
    increment = (HEIGHT - 2 * buffer) / (max(current_list) - min(current_list) + 1)
    for i in range(len(current_list)):
        height = math.ceil((current_list[i] - min(current_list) + 1) * increment)
        pygame.draw.rect(screen, (155, 155, 255), (buffer + i * ((WIDTH - 2 * buffer)/len(current_list)), HEIGHT - buffer - height, math.ceil((WIDTH - 2 * buffer)/len(current_list)), height))
    pygame.draw.rect(screen, (255, 255, 255), (buffer - 5, buffer - 5, (WIDTH - 2 * buffer) + 10, (HEIGHT - 2 * buffer) + 10), 5)

def draw_scroll():
    pygame.draw.rect(screen, (255, 255, 255), (WIDTH-20, scroll, 10,60))
    pygame.draw.circle(screen, (255,255,255), (WIDTH-15, scroll), 5)
    pygame.draw.circle(screen, (255,255,255), (WIDTH-15, 60 + scroll), 5)

def draw_rounded_square(x, y, width, height, color, curve):
    print("hello")
    
async def main():
    global alpha, scroll
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            #if event.type == pygame.KEYDOWN:
                #if event.key == pygame.K_s and drag_id == -1:
        screen.fill((0, 0, 0))
        if slide == "sort":
            draw_lists()
        if slide == "scroll":
            mouse_x, mouse_y = pygame.mouse.get_pos()
            scroll = mouse_y - 30
            if scroll < 20:
                scroll = 20
            elif scroll > 640:
                scroll = 640
            draw_scroll()
        alpha -= 1
        if alpha < 0:
            alpha = 0
        display.set_alpha(alpha)
        screen.blit(display,(10,10))
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

asyncio.run(main())