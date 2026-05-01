import pygame
from peewee import *
from random import choice
import pygame_textinput

con = SqliteDatabase('cafe.db')

class Customers(Model):
    id = AutoField(column_name='id')
    name = TextField(column_name='name')
    dessert = TextField(column_name='dessert')
    class Meta:
        database = con
        table_name = 'Customers'

class Teas(Model):
    id = AutoField(column_name='id')
    tea_type = TextField(column_name='tea type')
    request = TextField(column_name='request')
    dir_request = TextField(column_name='dir request')
    class Meta:
        database = con
        table_name = 'Teas'

class Leaderboard(Model):
    id = AutoField(column_name='id')
    name1 = TextField(column_name='name')
    ultday = TextField(column_name='day')
    class Meta:
        database = con
        table_name = 'Leaderboard'

class Button:
    """A class to make buttons"""
    def __init__(self, x:int, y:int, image:str, scale:int=1):
        self.image = pygame.transform.scale(image, ((image.get_width() * scale),(image.get_height() * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.clicked = False

    def draw_but(self):
        """Draws button on screen and makes it functionable
        (you can click the button with LMB)"""
        win.blit(self.image, (self.rect.x,self.rect.y))
        action = False
        mousePos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mousePos):
            if pygame.mouse.get_pressed()[0] and self.clicked == False:
                self.clicked = True
                action = True
            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False
        return action

def box_text(font:pygame.font, x_start:int, x_end:int, y_start:int, text:str, colour:tuple):
    """Renders the text, so it fits into a box"""
    x = x_start
    y = y_start
    words = text.split(' ')

    for word in words:
        word_t = font.render(word, True, colour)
        if word_t.get_width() + x <= x_end:
            win.blit(word_t, (x, y))
            x += word_t.get_width() + 2
        else:
            y += word_t.get_height() + 4
            x = x_start
            win.blit(word_t, (x, y))
            x += word_t.get_width() + 2

pygame.init()
width, height = 1200, 800
win = pygame.display.set_mode((width,height))
pygame.display.set_caption('Forest tea cafe <3')
FPS = 60
colors = {'whitish' : (252,236,236), 'pastel red' : (246, 142, 142), 'sage green' : (126, 159, 118)}
days = []
man = pygame.image.load('pict/man.png')
i=0
day = 0
money = 0
what = False
isplate = False
iscup = False
iswater = False
istea = 0
stop = False
trash = False
stop1 = False
stop2 = False
stop3 = False
stop4 = False
stop5 = False
stop6 = False
stop7 = False
rand_tea = ''
rand_req = ''
rand_dir_req = ''
ad = False
dessert = False
close = False
buydes = False
show_menu = False
customer = ''
pickdes = ''

start_button = Button(325, 250, pygame.image.load("pict/start.png").convert_alpha())
quit_button = Button(625, 250, pygame.image.load("pict/quit.png").convert_alpha())
quit1_button = Button(900, 600, pygame.image.load("pict/quit.png").convert_alpha())
tutorial_button = Button(475, 380, pygame.image.load('pict/tutorial.png').convert_alpha())
return_button = Button(950, 650, pygame.image.load('pict/return.png').convert_alpha())
ok_button = Button(900, 500, pygame.image.load("pict/ok.png").convert_alpha(), scale=0.5)
trash_button = Button(100, 170, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.2)
plates_button = Button(310, 580, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.15)
cup_button = Button(310, 685, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.15)
water_button = Button(10, 400, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.4)
bk_tea = Button(497, 644, pygame.image.load('pict/black tea.png').convert_alpha())
gr_tea = Button(611, 644, pygame.image.load('pict/green tea.png').convert_alpha())
ch_tea = Button(725, 643, pygame.image.load('pict/chamomile tea.png').convert_alpha())
gn_tea = Button(841, 643, pygame.image.load('pict/ginger tea.png').convert_alpha())
lv_tea = Button(960, 643, pygame.image.load('pict/lavender tea.png').convert_alpha())
ea_tea = Button(1075, 643, pygame.image.load('pict/echinacea tea.png').convert_alpha())
what_button = Button(820, 295, pygame.image.load('pict/what.png').convert_alpha())
ad_button = Button(795, -5, pygame.image.load('pict/ad.png').convert_alpha(),scale=0.7)
dessert_button = Button(1000, -5, pygame.image.load('pict/desserts.png').convert_alpha(),scale=0.7)
des1=Button(370, 110, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)
des2=Button(470, 110, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)
des3=Button(370, 160, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)
des4=Button(470, 160, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)
des5=Button(370, 205, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)
des6=Button(470, 205, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)
des7=Button(370, 255, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)
des8=Button(470, 255, pygame.image.load('pict/transparent_picture.png').convert_alpha(), scale=0.08)

req = Customers.select(Customers.name).execute()
customers=[str(el.name).replace('[', '').replace(']', '').replace("'", '') for el in req]
cus = customers[:4]

req1 = Customers.select(Customers.name, Customers.dessert).execute()
dict1 = {el.name: el.dessert for el in req1}

def draw_start_screen():
    """Draws the starting screen"""
    win.fill(colors['whitish'])
    win.blit(pygame.image.load('pict/title.png'), (110, 20))
    win.blit(pygame.image.load('pict/cake.jpg'), (475, 550))
    win.blit(pygame.image.load('pict/cup.png'), (110, 400))
    win.blit(pygame.image.load('pict/strawberry.png'), (780, 400))
    win.blit(pygame.font.SysFont('gabriola', 50).render('Made by AliNyash', True, colors['pastel red']), (900, 725))

def draw_main_screen():
    """Draws the main screen of the game"""
    global day, money
    font = pygame.font.SysFont('gabriola', 100)
    win.blit(pygame.image.load('pict/main room.png'),(0, 0))
    win.blit(font.render(f'{day}', True, colors['sage green']),(140,-5))
    win.blit(font.render(f'{money}', True, colors['whitish']), (1050, 455))

def make_tea():
    """Lets you make tea"""
    global isplate, iscup, istea, stop, trash, iswater
    if trash_button.draw_but():
        isplate = False
        iscup = False
        iswater = False
        stop = False
        istea = 0
        trash = True

    if plates_button.draw_but():
        trash = False
        isplate = True
    if cup_button.draw_but() and isplate:
        iscup = True
    if water_button.draw_but() and iscup:
        iswater = True

    if bk_tea.draw_but() and iswater and stop==False:
        istea = 1
        stop = True
    elif gr_tea.draw_but() and iswater and stop==False:
        istea = 2
        stop = True
    elif ch_tea.draw_but() and iswater and stop == False:
        istea = 3
        stop = True
    elif gn_tea.draw_but() and iswater and stop == False:
        istea = 4
        stop = True
    elif lv_tea.draw_but() and iswater and stop == False:
        istea = 5
        stop = True
    elif ea_tea.draw_but() and iswater and stop == False:
        istea = 6

    if isplate:
        win.blit(pygame.image.load('pict/plate.png'), (475, 475))
    if iscup:
        win.blit(pygame.image.load('pict/pl_cup.png'), (475, 467))
    if iswater:
        win.blit(pygame.image.load('pict/water_cup.png'), (475, 467))
    if istea==1:
        win.blit(pygame.image.load('pict/bk_tea_cup.png'), (475, 467))
    elif istea==2:
        win.blit(pygame.image.load('pict/gr_tea_cup.png'), (475, 467))
    elif istea ==3:
        win.blit(pygame.image.load('pict/ch_tea_cup.png'), (475, 467))
    elif istea==4:
        win.blit(pygame.image.load('pict/gn_tea_cup.png'), (475, 467))
    elif istea==5:
        win.blit(pygame.image.load('pict/lv_tea_cup.png'), (475, 467))
    elif istea==6:
        win.blit(pygame.image.load('pict/ea_tea_cup.png'), (475, 467))

    if trash:
        win.blit(pygame.image.load('pict/counter.png'),(475, 467))

def customer():
    """Draws the customer and makes them functionable"""
    global stop1, rand_tea, rand_req, rand_dir_req, what, isplate, iscup, istea, iswater, money, day, stop2, stop3, stop4, man, i, days, stop, cus, customer1, stop6
    stop4 = False
    win.blit(pygame.font.SysFont('gabriola', 100).render(f'{day}', True, colors['sage green']), (140, -5))

    if stop3==False:
        customer1 = str(choice(cus)).replace("'",'')
        man = pygame.image.load(f'pict/{customer1.lower()}.png')
        stop3=True

    win.blit(man,(567,100))

    if stop1==False:
        req = Teas.select().where(Teas.id==choice('123456')).limit(1)
        rand_tea = int(str([el.id for el in req]).replace('[','').replace(']','').replace("'",''))
        rand_req = str([el.request for el in req]).replace('[','').replace(']','').replace('"','')
        rand_dir_req = str([el.dir_request for el in req]).replace('[', '').replace(']', '').replace("'", '')
        stop1=True

    sp_bub = pygame.image.load('pict/speech_bubble1.png')
    win.blit(sp_bub, (750, 100))
    box_text(pygame.font.SysFont('gabriola', 40),773,1100,145,rand_req,colors['pastel red'])

    if what_button.draw_but():
        what = True

    if what:
        win.blit(sp_bub, (750, 100))
        box_text(pygame.font.SysFont('gabriola', 40), 773, 1100, 145, rand_dir_req, colors['pastel red'])

    if istea==rand_tea:
        if stop2==False:
            money+=10 if what else 20
            win.blit(pygame.image.load('pict/counter.png'), (475, 467))
            isplate = False
            iscup = False
            iswater = False
            istea = 0
            stop6 = False
            stop3 = False
            stop1 = False
            stop = False
            what = False
            i+=1
            stop2=True

    if i%5==0 and i not in days and stop4==False:
        days.append(i)
        day+=1
        if i>1:
            money-=i+25
        stop4=True

def shop_menu():
    """Draws the shop buttons and makes them functionable"""
    global ad_button, dessert_button, money, cus, customers, ad, dessert, des1, des2, des3, des4, des5, des6, des7, des8, customer1, pickdes, stop5, stop6
    try:
        if ad_button.draw_but() and ad == False and money>=50:
            money-=50
            del ad_button
            cus = customers
            ad = True
    except NameError:
        pass

    try:
        if dessert_button.draw_but() and dessert == False and money>=50:
            money-=50
            del dessert_button
            dessert = True
    except NameError:
        pass

    if dessert:
        win.blit(pygame.image.load('pict/menu.png'),(350,120))

    if des1.draw_but() and dessert and stop6==False:
        pickdes = 'Ice cream'
        stop5 = False
        stop6 = True
    elif des2.draw_but() and dessert and stop6==False:
        pickdes = 'Cheese cake'
        stop5 = False
        stop6 = True
    elif des3.draw_but() and dessert and stop6==False:
        pickdes = 'Croissant'
        stop5 = False
        stop6 = True
    elif des4.draw_but() and dessert and stop6==False:
        pickdes = 'Bun'
        stop5 = False
        stop6 = True
    elif des5.draw_but() and dessert and stop6==False:
        pickdes = 'Popcorn'
        stop5 = False
        stop6 = True
    elif des6.draw_but() and dessert and stop6==False:
        pickdes = 'Carrot cake'
        stop5 = False
        stop6 = True
    elif des7.draw_but() and dessert and stop6==False:
        pickdes = 'Chocolate'
        stop5 = False
        stop6 = True
    elif des8.draw_but() and dessert and stop6==False:
        pickdes = 'Caramel apple'
        stop5 = False
        stop6 = True

    if pickdes == dict1[customer1] and dessert and stop5==False:
        money+=50
        stop5=True

def draw_tutorial_screen():
    """Draws the tutorial screen"""
    win.blit(pygame.image.load('pict/tutorial1.png'), (0, 0))

def draw_end_screen():
    """Draws the end screen and the leaderboard"""
    win.blit(pygame.image.load('pict/end.png'), (0, 0))
    lb = Leaderboard.select(Leaderboard.name1, Leaderboard.ultday).order_by(Leaderboard.ultday.desc()).execute()
    dict1 = str({el.name1: el.ultday for el in lb}).replace('{','').replace('}','').replace("'",'').replace('"','')
    box_text(pygame.font.SysFont('gabriola', 70),50,500,300,dict1,colors['whitish'])


def main():
    """The main function of the game"""
    global day, money, stop, stop2, stop7, colors
    game_state = 'start_menu'
    inp = False
    name = ''
    inp_box = pygame_textinput.TextInputVisualizer()
    inp_name = pygame.font.SysFont('gabriola', 40).render('Input name:',True,colors['sage green'])
    clock = pygame.time.Clock()
    run = True
    while run:
        clock.tick(FPS)
        if game_state == 'start_menu':
            draw_start_screen()
            if start_button.draw_but():
                game_state = 'game'
            elif quit_button.draw_but():
                run = False
            elif tutorial_button.draw_but():
                game_state = 'tutorial'

        elif game_state == 'game':
            if money>=0:
                # day = 40
                # game_state = 'end'
                stop2 = False
                draw_main_screen()
                make_tea()
                customer()
                shop_menu()
            else:
                game_state = 'end'

        elif game_state == 'tutorial':
            draw_tutorial_screen()
            if return_button.draw_but():
                game_state = 'start_menu'

        elif game_state == 'end':
            draw_end_screen()
            if inp == False:
                inp_box.update(pygame.event.get())
                win.blit(inp_box.surface,(700,400))
                win.blit(inp_name, (700, 330))
                if ok_button.draw_but():
                    name = str(inp_box.value)
                    inp = True
            elif inp == True and stop7 == False:
                rec = Leaderboard.insert(name1 = name, ultday = day)
                rec.execute()
                stop7 = True
            elif inp:
                win.blit(pygame.image.load('pict/lol.jpg'), (800, 300))
                win.blit(pygame.font.SysFont('gabriola', 50).render('Це джем)))', True, colors['whitish']),(800, 250))

            if quit1_button.draw_but():
                run = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        pygame.display.update()

    pygame.quit()

if __name__ == '__main__':
    main()
