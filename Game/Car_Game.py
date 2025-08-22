import webbrowser

import pygame

pygame.init()

screen_width = 600
screen_height = 600
win = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Carpaws")
clock = pygame.time.Clock()

cursor_width = 32
cursor_height = 32
cursor_image = pygame.image.load("ezgif.gif")
cursor_image = pygame.transform.scale(cursor_image, (cursor_width, cursor_height))

bg_image = pygame.image.load("catbg.jpeg")
bg_image = pygame.transform.scale_by(bg_image, 0.65)


cat_icon_width = 50
cat_icon_height = 50
cat_icon_image = pygame.image.load("catshop.png")
cat_icon_image = pygame.transform.scale(cat_icon_image, (cat_icon_width, cat_icon_height))

discord_icon_width = 40
discord_icon_height = 40
discord_icon_image = pygame.image.load("discordremake.png")
discord_icon_image = pygame.transform.scale(discord_icon_image, (discord_icon_width, discord_icon_height))

pygame.mouse.set_visible(False)




def go_to_website():
    webbrowser.open("https://www.catgame.com")

def go_to_discord():
    webbrowser.open("https://discord.gg/4qz2rshEMy")

def increase_score():
    global score
    score += 1

score = 0
font = pygame.font.Font(None, 36)

running = True
while running:
    win.fill((192, 194, 201))
    win.blit(bg_image, ((screen_width/2)-bg_image.get_width()/2 , (screen_height/2)-bg_image.get_height()/2))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if cat_icon_rect.collidepoint(event.pos):
                    go_to_website()
                elif discord_icon_rect.collidepoint(event.pos):
                    go_to_discord()
                else:
                    increase_score()


    text = font.render(str(score), True, (255, 255, 255))
    win.blit(text, (screen_width/2, 30))
    margin = -20

    font_small = pygame.font.Font(None, 24)  # 24 punto büyüklüğünde bir font oluştur
    text_small = font_small.render("Cars", True, (255, 255, 255))


    text_rect_small = text_small.get_rect()
    text_rect_small.bottomleft = (18, screen_height - 5)
    win.blit(text_small, text_rect_small)

    cat_icon_rect = win.blit(cat_icon_image, (10, screen_height - cat_icon_height + margin + 3))
    discord_icon_rect = win.blit(discord_icon_image , (540, screen_height - discord_icon_height + margin))

    mouse_x, mouse_y = pygame.mouse.get_pos()
    if cat_icon_rect.collidepoint((mouse_x, mouse_y)):
        cat_icon_image.set_alpha(128)
    else:
        cat_icon_image.set_alpha(255)

    if discord_icon_rect.collidepoint((mouse_x, mouse_y)):
        discord_icon_image.set_alpha(128)
    else:
        discord_icon_image.set_alpha(255)


    win.blit(cursor_image, (mouse_x, mouse_y))



    pygame.display.update()
    clock.tick(60)

pygame.quit()
