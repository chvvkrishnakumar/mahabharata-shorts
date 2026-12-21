"""The princes' apprenticeships. Cues for the original bird lesson live in staging."""
from math import cos, pi, sin
from performers import GOLD, GARNET, INK, LIGHT, grad, gold, arrow, bow, diadem
from .war import AQUA, BRONZE, SKY, ease, glint, lamp, man

EXTRA = {
    'parashurama': ('king', '#874029', 16, 'sage'),
    'kripa': ('king', '#a2692f', 0, 'silver'),
}


def pot(d, x, y, neck, level):
    """Cutaway showing the water inside the vessel."""
    with d.at(x, y):
        d.path(gold(-71, 69), (-neck, -39), (0, -5, -93, -9, -44, 81), (0, 93), (44, 81),
               (93, -9, 0, -5, neck, -39), line=INK, w=3)
        d.oval(0, 35, 45, 42, '#864428', LIGHT, 2)
        with d.at():
            d.c.arc(0, 35, 44, 0, 2*pi)
            d.c.clip()
            y0 = 79-84*level
            d.path(grad(0, y0, 0, 80, AQUA, SKY), (-52, y0), (52, y0), (52, 81), (-52, 81))
        d.oval(0, -39, neck, 5, INK, GOLD, 4)


def beetle(d, x, y, k, t):
    with d.at(x, y, k, -.37):
        for b in (-1, 1):
            for j in (-1, 0, 1):
                d.stroke(INK, 4, (b*10, j*9), (b*26, j*13), (b*32, j*14+7*sin(t*18+j*4)))
        d.oval(0, -18, 11, 14, INK)
        d.oval(0, 3, 16, 23, grad(-16, 0, 16, 0, INK, '#437061', INK), INK, 2)
        d.stroke(INK, 2, (0, -17), (0, 24))


def bell(d, x, y, k, angle):
    with d.at(x, y, k, angle):
        d.oval(0, 0, 6, 11, None, GOLD, 4)
        d.oval(0, 54, 9, 11, BRONZE, GOLD, 2)
        d.path(gold(-30, 30), (-31, 53), (-19, 26, -19, 7, 0, 6),
               (19, 7, 19, 26, 31, 53), line=INK, w=2)
        d.stroke(BRONZE, 4, (-20, 40), (20, 40))
        d.gem(0, 26, .72)


def play(s):
    d, t, u, a = s.d, s.t, s.u, s.action
    m = ease(u)

    def stage():
        return d.at(s.cx, .43*s.h, s.k)

    if a in ('ballBelow', 'grassChain', 'haulBall'):
        if a == 'haulBall':
            man(s, 0, -83, 141, .79, 'lift', v=m, flip=False)
        with stage():
            if a != 'haulBall':
                for j in range(8):
                    y = -186+43*j
                    for b in (-1, 1):
                        with d.at(b*124, y, flip=b<0):
                            d.path(grad(0, 0, 86, 0, '#b78154', INK), (-4+6*(j%2), 0),
                                   (240, 0), (240, 42), (0, 42), line=INK, w=2)
            else:
                d.oval(64, 111, 104, 36, INK, BRONZE, 16)
            d.oval(0 if a!='haulBall' else 61, 123, 88+8*sin(t*3), 17, SKY, AQUA, 2)
            x = 53-58*m if a=='haulBall' else 34*sin(t*2) if a=='ballBelow' else 0
            y = 101-147*m if a=='haulBall' else 108+6*cos(t*3)
            d.oval(x, y, 27, 27, grad(x-22, y-16, x+12, y+21, '#ffcb64', GARNET, INK), GOLD, 2)
            d.stroke(GOLD, 3, (x-24, y-8), (x, y+11, x+22, y+9, x+26, y))
            if a!='ballBelow':
                for j in range(6):
                    f = 1 if a=='haulBall' else ease(u, j*.145, j*.145+.24)
                    if not f:
                        continue
                    with d.at(x, y-14-j*39-(1-f)*300):
                        d.path('#639329', (0, 0), (-8, -22, 0, -38, -2, -53),
                               (10, -32, 4, -17, 0, 0), line=LIGHT, w=1.4)
                        glint(d, 0, -2, .41*sin(pi*f))

    elif a == 'flourMilk':
        with stage():
            with d.at(-90+36*m, -89, 1, .18+1.04*sin(m*pi)):
                d.path(gold(-41, 43), (-50, -10), (-35, 51, 41, 48, 46, -10), line=INK, w=3)
                d.oval(0, -10, 48, 13, '#fff7db', GOLD, 2)
            d.oval(0, 61, 113, 40, '#ccc4ab', GOLD, 4)
            for j in range(67):
                q = (m*2.7+j*.618)%1
                x = (-52+44*m)*(1-q)+31*sin(j*5)*q
                d.oval(x, -49+113*q*q, 3, 4, '#fffbed')
            d.oval(0, 61, 3+95*m, 1+32*m, '#fffbed')
            d.path(gold(-112, 112), (-114, 62), (-78, 107, 76, 107, 114, 62),
                   (86, 184, -86, 184, -114, 62), line=INK, w=3)
            d.gem(0, 118, 1.34)

    elif a in ('twoPots', 'skyWater'):
        if a == 'skyWater':
            man(s, 0, -87, 145, .74, 'aim', flip=False)
        with stage():
            if a == 'twoPots':
                pot(d, -90, 28, 14, .32*m)
                pot(d, 90, 28, 41, ease(u, .03, .67))
                for b in (-1, 1):
                    for j in range(22):
                        x = b*90+(8 if b<0 else 32)*sin(j*7.4)
                        d.oval(x, -156+145*((1.77*u+j*.23)%1), 3, 6, AQUA)
            else:
                pot(d, 95, 60, 18, ease(u, .37, .86))
                for j in range(48):
                    q = (u*1.9+j*.23)%1
                    d.oval(14+81*q, -54-74*sin(pi*q)+75*q+7*sin(j), 3, 3, AQUA)
                glint(d, 12, -57, .6+.24*sin(t*6))

    elif a == 'gust':
        with stage():
            lamp(d, 0, 13, 3.3, t, 1-ease(u, .17, .55))
            for j in range(6):
                x = -341+633*m-31*j
                y = -111+23*j
                d.stroke((.96, .94, .81, .4), 2, (x, y), (x+87, y-20, x+112, y+12, x+174, y))
            d.oval(0, 0, 768, 560, (.02, .04, .13, .81*ease(u, .22, .76)))
            if u>.45:
                d.stroke((.9, .9, 1, .43), 4, (0, 6), (43, -81, 51+67*m, -83, 113*m, -167))

    elif a == 'nightShot':
        man(s, 0, -139, 103, .68, 'release', flip=False, v=ease(u, .31, .5))
        with stage():
            q = ease(u, .39, .71)
            for j in range(3):
                r = 2+106*((u*2+j/3)%1)
                d.oval(104, -25, r, r, None, (1, .85, .53, .72*(1-r/110)), 2)
            d.stroke(GOLD, 3, (123, -209), (110, -68))
            bell(d, 110, -68, 1.06, .13+.72*q*sin(17*t))
            arrow(d, -116+116*q+214*ease(u, .7, .98), -28, 106)
            glint(d, 99, -27, sin(pi*ease(u, .62, .85)))

    elif a == 'clayTeacher':
        man(s, 0, -104, 147, .78, 'reach', v=m)
        with stage():
            clay = grad(10, 0, 141, 0, '#743a25', '#df975b', '#773315')
            d.oval(69, 134, 89, 18, clay, INK, 3)
            with d.at(69, 129, 1, sy=.15+.85*m):
                d.path(clay, (-74, 0), (-73, -104, -33, -87, -26, -133),
                       (26, -133), (33, -87, 73, -104, 74, 0), line=INK, w=2)
                d.oval(0, -207, 32, 37, '#8c492a', INK, 3)
                d.oval(0, -153, 54, 66, grad(-43, 0, 51, 0, '#7c412c', '#df975b', '#843b1d'), INK, 3)
                d.path('#98532c', (-48, -150), (0, -103, 27, -133, 49, -155),
                       (36, -37), (0, -14), (-26, -53), line=INK, w=2)
                for b in (-1, 1):
                    d.stroke(INK, 4, (b*11, -163), (b*34, -168))
                    d.stroke('#f5c098', 3, (b*13, -154), (b*29, -156))
                d.stroke(LIGHT, 4, (0, -195), (0, -177))

    elif a == 'sevenShafts':
        with stage():
            with d.at(64, -16, r=.12*sin(9*t)):
                d.path(grad(-43, 0, 102, 0, '#ffd681', '#97572b'), (-40, 17), (-63, -67), (-19, -58),
                       (67, -114), (56, -46), (96, 48), (85, 126), (-29, 117),
                       (-23, 67), (-119, 43), (-116, 17), line=INK, w=3)
                d.path(INK, (-121, 37), (-27, 43), (-74, 58))
                d.oval(-112, 19, 15, 10, INK)
                d.oval(-12, -8, 11, 13, INK, LIGHT, 2)
                d.oval(-16, -10, 3, 4, LIGHT)
                d.stroke(GARNET, 11, (-27, 83), (80, 97))
                for j in range(7):
                    f = ease(u, .11*j, .11*j+.24)
                    with d.at(-111+6*j-296*(1-f), 38+4*j, .73, (j-3)*.24):
                        arrow(d, -157, 0, 157)

    elif a == 'slowDraw':
        with stage():
            pull = ease(u, .06, .46)-.24*ease(u, .45, .6)+.91*ease(u, .62, .98)
            x = -13-45*pull+3*sin(13*t)
            bow(d, 74, 0, x, False)
            with d.at(x-39, 8):
                d.path('#b56d44', (-169, -18), (-8, -33), (17, 37), (-179, 48), line=INK, w=2)
                for j in range(4):
                    d.stroke('#713720', 16, (7, 13*j-24), (38, 13*j-24))
                    d.stroke('#f0be96', 13, (7, 13*j-24), (38, 13*j-24))
                d.stroke('#fff6ce', 20, (-7, -29), (-4, 38))
                d.stroke(GOLD, 11, (-47, -26), (-41, 41))

    elif a == 'omens':
        with stage():
            with d.at(-105+29*m, 0, .87, .19*sin(t*3)):
                for b in (-1, 1):
                    with d.at(flip=b<0):
                        d.path(LIGHT, (27, -66), (42, -132, 59, -91, 68, -157), (87, -76, 46, -53, 27, -66), line=INK, w=2)
                        d.oval(74, -43, 38, 14, '#f7cca2', INK, 3)
                d.oval(0, -13, 56, 76, '#fbe4c0', INK, 3)
                d.oval(0, 40, 46, 32, '#d59a87', INK, 3)
                for b in (-1, 1):
                    d.oval(18*b, 33, 6, 4, INK)
                    d.oval(31*b, -27, 8, 10, INK, LIGHT, 3)
                bell(d, 0, 79, 1, .28*sin(5*t))
            beetle(d, 143-46*m, 180-259*m, .81+.47*m, t)

    elif a == 'lostBell':
        with stage():
            q = ease(u, .37, .93)
            d.stroke(BRONZE, 14, (-141, -180), (-18, -94), (0, -61))
            d.stroke(BRONZE, 14, (141, -180), (18, -94), (53*q, -61-68*q))
            with d.at(-318+598*u, -72, 1, -.05):
                arrow(d, 0, 0, 93)
            bell(d, 0, -61+180*q*q, 1.48, 1.44*q)
            glint(d, 0, -73, sin(pi*ease(u, .31, .47)))

    elif a == 'burrow':
        with stage():
            d.path(grad(0, -79, 0, 139, '#ffa96b', '#9d4424'), (-351, 138),
                   (-239, 22, -78, -153, 332, -78), (304, 226), (-349, 229), line=INK, w=3)
            d.stroke(GOLD, 38, (-174, 31), (-116, 43, -104, 129, -96, 197))
            d.stroke(GARNET, 25, (-174, 31), (-116, 43, -104, 129, -96, 197))
            beetle(d, 105-107*m, -118+112*m, .91-.39*m, t)
            q = ease(u, .63, 1)
            if q:
                d.oval(2-41*q, 7+30*q, 7*q, 11*q, GARNET)
                d.stroke(GARNET, 4, (3, 7), (2-41*q, 7+30*q))

    elif a == 'splitShot':
        with stage():
            for j in (-1, 0, 1):
                x, y = 90-17*j, 87*j
                f = ease(u, .22*(j+1), .5+.22*(j+1))
                d.stroke(BRONZE, 7, (x, y), (x+119, y-50))
                for k, col in enumerate([GOLD, GARNET, LIGHT, SKY]):
                    d.oval(x, y, 38-9*k, 38-9*k, col)
                with d.at(x-207*(1-f), y*f, 1, .29*j):
                    arrow(d, -163, 0, 158)
                    glint(d, 0, 0, .8*sin(pi*ease(f, .88, 1)))

    elif a == 'anga':
        man(s, 0, 0, 211, .73, 'pray', v=1, flip=False)
        with stage():
            with d.at(-84-194*ease(u, .38, .69), -133, .61, 1.03):
                pot(d, 0, 0, 32, .83-.71*m)
            if u<.54:
                for j in range(19):
                    f = (u*2.6+j/19)%1
                    d.oval(-59+67*f, -148+101*f*f, 3, 5, AQUA)
            q = ease(u, .46, .92)
            with d.at(0, -208+163*q, 1.07):
                diadem(d, 'crown', GOLD)
            glint(d, 5, -131, .85*sin(pi*ease(u, .81, 1)))
    else:
        raise ValueError(a)
