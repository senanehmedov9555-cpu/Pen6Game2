import pygame
from random import randint

pygame.init()
pygame.mixer.init()
cl = pygame.time.Clock()
screen = pygame.display.set_mode((1000, 600))

pic = ['GO1', 'GSA1', 'GSA2', 'GSA3', 'GSA4']
pict = ['GO1', 'GSA1', 'GSA2', 'GSA3', 'GSAT4']
picso = ['GO1', 'GSO1', 'GSO2', 'GSO3', 'GSO4']
picsot = ['GO1', 'GSO1', 'GSO2', 'GSO3', 'GSOT4']

bg = pygame.image.load('images/bg.jpg')
ball = pygame.image.load('images/ball1.PNG')

surfso = [pygame.image.load(f"images/{i}.PNG") for i in picso]
surf = [pygame.image.load(f"images/{i}.PNG") for i in pic]
surft = [pygame.image.load(f"images/{i}.PNG") for i in pict]
surfsot = [pygame.image.load(f"images/{i}.PNG") for i in picsot]

gk_m = pygame.image.load("images/GO1.PNG")
gk_mt = pygame.image.load("images/GGOT2.PNG")
gk_m1 = pygame.image.load("images/GGO2.PNG")
menubg = pygame.image.load("images/menubg.png")
menubg1 = pygame.image.load("images/menu1bg.png")
menu = True
font = pygame.font.SysFont("fonts/DejaVuSans.ttf", 50)
font1 = pygame.font.SysFont("fonts/DejaVuSans.ttf", 100)
goal_sounds = "sounds/bbc-profession-07013071_OW3mWEAH.mp3"
save_sounds = "sounds/Football 7.mp3"
kick_sounds = "sounds/freesound_community-soccer-ball-kick-37625 (1).mp3"
rcell1 = {}
click = 0
click1 = None
user = None
menu_click = None
game = True
colortext=(255,255,255)
restart = True
for i in range(3):
    rcell1[i] = pygame.Rect(760, 165+105*i, 215, 80)
def play_sound(sound_file):
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
while restart:
    game = True
    menu = True
    menu_click = False
    while menu == True:

        screen.blit(menubg, (0, 0))
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if e.button == 1:
                    click_pos = e.pos
                    for i in range(3):
                        if rcell1[i].collidepoint(click_pos):
                            click = i
                            menu_click = True
                            break
        if menu_click:

            if click == 1:
                t1 = font.render("Bu oyun pythonda pygame kitabxanası ilə yazılıb.", True, colortext)
                t2 = font.render("Oyunun Dizayneri: Əli İsmayılov ", True, colortext)
                t3 = font.render("Oyunun Proqramçıları: Sənan Əhmədov,Rəsul Vəliyev", True, colortext)
                screen.blit(t1,(20,500))
                screen.blit(t2, (20, 535))
                screen.blit(t3, (20, 570))
            elif click == 2:
                menu = False
                game = False
                restart = False
            elif click == 0:
                rcell2 = {}
                menus = True
                for i in range(2):
                    rcell2[i] = pygame.Rect(70 + 595*i, 175, 250, 320)
                while menus == True:

                    screen.blit(menubg1,(0, 0))
                    for e in pygame.event.get():
                        if e.type == pygame.QUIT:
                            pygame.quit()
                            exit()
                        if e.type == pygame.MOUSEBUTTONDOWN:
                            if e.button == 1:
                                click_pos1 = e.pos
                                for i in range(2):
                                    if rcell2[i].collidepoint(click_pos1):
                                        click1 = i

                                        if click1 == 0:
                                            user = "GS"
                                        elif click1 == 1:
                                            user = "BJK"
                                        menus = False
                                        menu = False
                                        menu_click = False
                                        break

                    pygame.display.update()
                    cl.tick(60)

        pygame.display.update()
        cl.tick(60)

    rcell = {}
    for i in range(3):
        rcell[i] = pygame.Rect(173 + 215 * i, 100, 215, 290)


    x_gk, y_gk = 445, 90
    x_ball, y_ball = 485, 430
    gk = gk_m
    vurush = False
    tg = 0
    hedef = 0
    gk_target = 0
    index = 0

    player_score = 0
    gk_score = 0
    textpl = font.render('Futbolçu' , True, (255, 255, 255))
    textgk = font.render('Qapıçı' , True, (255, 255, 255))


    while game:
        screen.fill((255, 255, 255))
        screen.blit(bg, (0, 0))


        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                game = False


            if e.type == pygame.MOUSEBUTTONDOWN and not vurush:
                if e.button == 1:
                    mouse_pos = e.pos
                    for i in range(3):
                        if rcell[i].collidepoint(mouse_pos):
                            hedef = i
                            gk_target = randint(0, 2)  # Funksiya () mötərizə ilə yazılır
                            vurush = True
                            tg = 0
                            break
        index = (tg // 5) % 5
        if vurush:

            if gk_target == hedef:

                if gk_target == 0:
                    gk = surfsot[index]
                    x_gk -= 10.5
                elif gk_target == 2:
                    gk = surft[index]
                    x_gk += 2.4
                elif gk_target == 1:
                    gk = gk_m1
                    x_gk = 400
                    y_gk = 155
                    if y_ball < 300:
                        gk = gk_mt

            else:

                if gk_target == 0:
                    gk = surfso[index]
                    x_gk -= 10.5
                elif gk_target == 2:
                    gk = surf[index]
                    x_gk += 2.4
                elif gk_target == 1:
                    gk = gk_m
                    y_gk = 90

            if gk_target != 1:
                if index == 4:
                    y_gk = 220
                elif index == 3:
                    y_gk = 150
                elif index == 2:
                    y_gk = 110
                elif index == 1:
                    y_gk = 80
                else:
                    y_gk = 90

            if hedef == 0:
                x_ball -= 11.375
            elif hedef == 2:
                x_ball += 11.375

            y_ball -= 6
            tg += 1

            if tg >= 25:
                play_sound(kick_sounds)
                if gk_target == hedef:
                    gk_score += 1
                    play_sound(save_sounds)
                else:
                    player_score += 1
                    play_sound(goal_sounds)

                pygame.time.delay(1000)
                vurush = False
                tg = 0
                x_ball, y_ball = 485, 430
                x_gk, y_gk = 445, 90
                gk = gk_m


        textgks = font1.render(str(gk_score), True, (255, 255, 255))
        textpls = font1.render(str(player_score), True, (255, 255, 255))

        if user == "BJK":
            screen.blit(textpl, (850, 210))
            screen.blit(textpls, (850, 230))
            screen.blit(textgk, (22, 210))
            screen.blit(textgks, (22, 230))

        else:
            screen.blit(textpl, (7, 210))
            screen.blit(textpls, (22, 230))
            screen.blit(textgk, (850, 210))
            screen.blit(textgks, (850, 230))


        if gk_score + player_score == 5:
            game = False
            restart = True
            menu = True
            menu_click = False
            click = 0
            click1 = 0
            user = None
            player_score = 0
            gk_score = 0


            # Top və qapıçının yerini sıfırla
            x_ball, y_ball = 485, 430
            x_gk, y_gk = 445, 90
            vurush = False
            menus = True
            tg = 0
        screen.blit(ball, (x_ball, y_ball))
        screen.blit(gk, (x_gk, y_gk))

        pygame.display.update()
        cl.tick(60)

pygame.quit()