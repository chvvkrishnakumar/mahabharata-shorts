"""From the Kashi procession to Pandu's coronation."""
from math import sin, cos, pi
from performers import INK, GOLD, GARNET, LIGHT, gold, grad, arrow, diadem
from props import horse, chariot, lotus
from .training import beetle, EXTRA as TRAINING
from .war import AQUA, BRONZE, ease, glint, lamp, man, EXTRA as WAR

EXTRA = {
    'parashurama': TRAINING['parashurama'],
    'shikhandi': WAR['shikhandi'],
    'shiva': ('bhima', '#579cb0', 16, 'sage'),
    'sthuna': ('king', '#2e9380', 0, 'wing'),
    'parashara': ('king', '#b07438', 16, 'sage'),
    'mandavya': ('king', '#8a3d32', 16, 'silver'),
    'dharma': ('king', '#be6f32', 0, 'silver'),
    'thief': ('nakula', '#3e334b', 0, 'wrap'),
    'guard': ('bhima', '#876746', 0, 'wrap'),
}


def play(s):
    d, t, u, a = s.d, s.t, s.u, s.action
    m = ease(u)

    def stage():
        return d.at(s.cx, .43*s.h, s.k)

    if a == 'kashiFlight':
        x, y = -142+181*u, 135-5*abs(sin(t*8))
        for i in (3, 2, 1, 0):
            man(s, i, x+71-51*i, y-62, .43 if i else .55,
                'heart' if i else 'pull', flip=i>0, mood='fear' if i else 'focus')
        with stage():
            horse(d, x+199, y+20, .79, t)
            d.stroke(GOLD, 3, (x+120, y-195), (x+296, y-122))
            chariot(d, x, y+19, .84, t)
            for j in range(18):
                p = (t+j*.233)%1
                d.oval(x-47-233*p, y+15-22*p*sin(j), 5+16*p, 4+9*p, (.88, .65, .35, .42*(1-p)))

    elif a == 'closedDoors':
        man(s, 1, 53-26*m, 115, .65, 'warn')
        with stage():
            gap = 164*(1-ease(u, .06, .64))
            for side in (-1, 1):
                with d.at(side*gap, 0, flip=side<0):
                    d.path(grad(0, 0, 217, 0, '#6b2534', '#ae5737', '#451a35'),
                           (0, -332), (470, -332), (470, 175), (0, 175), line=INK, w=7)
                    d.stroke(gold(4, 22), 16, (11, -291), (11, 174))
                    for j in range(5):
                        y = 57*j-149
                        d.stroke(BRONZE, 9, (20, y), (314, y))
                        for x in range(25, 316, 43):
                            d.gem(x, y, 1, GOLD)
                    d.oval(59, -30, 25, 29, None, GOLD, 7)
                    d.gem(59, -60, 1.52)
            glint(d, 0, -31, 1.21*sin(pi*ease(u, .57, .73)))
        man(s, 0, -93-32*m, 171, .77, 'reach', v=1-ease(u, .53, 1), mood='grief')

    elif a == 'stalemate':
        with stage():
            d.oval(-158*cos(pi*m), -94-79*sin(pi*m), 35, 35, LIGHT, GOLD, 2)
            d.oval(0, 0, 659, 443, (.05, .04, .13, .63*abs(cos(pi*m))))
        for i, side in enumerate((-1, 1)):
            man(s, i, 141*side, 141, .56, 'release', flip=i==1, v=(u*3)%1)
        with stage():
            for j in range(3):
                f = ease(u, .32*j, .32*j+.23)
                fall = ease(u, .32*j+.23, .32*j+.36)
                if f == 0 or fall == 1:
                    continue
                for side in (-1, 1):
                    with d.at(side*(66*(1-f)+72*fall), -12+211*fall*fall, .7,
                              -side*3.22*fall, flip=side>0):
                        arrow(d, -77, 0, 77)
                glint(d, 0, -12, 1.1*sin(pi*ease(u, .32*j+.17, .32*j+.31)))

    elif a == 'ember':
        man(s, 0, -97, 131, .71, 'pray')
        with stage():
            lamp(d, -24, 89, .97, t, 1-ease(u, .06, .41))
            f = ease(u, .18, .81)
            lotus(d, 94, 106, .35+.4*f, f)
            for j in range(12):
                b = max(0, f-.013*j)
                x, y = -24+118*b, 68-155*sin(pi*b)-26*b
                d.oval(x, y, 10-j*.7, 12-j*.76, LIGHT if j<4 else GOLD)
            glint(d, 94, 43, 1.2*ease(u, .73, 1))

    elif a == 'exchange':
        # Two orbits cross. The forms swap under the flash, the glows keep their places.
        for j, side in enumerate((-1, 1)):
            x = side*94*cos(pi*m)
            y = 118+32*side*sin(pi*m)
            man(s, j, x, y, .69, 'open', flip=x>0)
        with stage():
            for side, col in [(-1, AQUA), (1, LIGHT)]:
                for j in range(17):
                    b = j*2*pi/17+side*m*5
                    d.oval(side*94+69*cos(b), -14+143*sin(b), 3, 5, col)
            glint(d, 0, -17, 3.2*sin(pi*ease(u, .31, .69)))

    elif a == 'emptySeat':
        with stage():
            d.oval(0, -36, 123, 153, grad(-113, 0, 122, 0, INK, GARNET, INK), GOLD, 12)
            for side in (-1, 1):
                x = side*103
                d.stroke(gold(x-10, x+10), 22, (x, -159), (x, 146))
                d.gem(x, -158, 2)
                d.oval(x, 17, 22, 19, GOLD, INK, 3)
            d.path(GARNET, (-139, 92), (-88, 36), (88, 36), (139, 92), line=GOLD, w=5)
            d.stroke(gold(-141, 141), 15, (-139, 99), (139, 99))
            # The marriage garland comes apart above the vacant cushion.
            for j in range(27):
                b = pi*j/26
                f = ease(u, .025*abs(j-13), .65+.025*abs(j-13))
                x, y = 99*cos(b)+27*f*sin(t*3+j), -133+103*sin(b)
                with d.at(x, y+(78-y)*f*f, .65, f*4+j):
                    for i in range(5):
                        d.oval(8*cos(i*1.26), 8*sin(i*1.26), 7, 7, LIGHT if j%3 else '#f57759')
                    d.oval(0, 0, 6, 6, GOLD)

    elif a == 'riverCall':
        man(s, 0, -97, 144, .76, 'pray')
        q = ease(u, .21, .83)
        with stage():
            for j in range(4):
                r = 1+(u+.24*j)%1*142
                d.oval(67, 127, r, .17*r, None, (.51, .94, 1, 1-r/144), 3)
        with d.at():
            # Reveal Vyasa from the sparkling water as the invocation reaches him.
            d.c.rectangle(0, s.h*.43+(128-290*q)*s.k, s.w, 300*s.k)
            d.c.clip()
            man(s, 1, 82, 128, .72, 'open')
        with stage():
            for j in range(21):
                d.oval(77+56*cos(t*5+j), 126-290*q+11*sin(j*4), 3, 5, AQUA)
            glint(d, 83, 121-278*q, sin(pi*q))

    elif a == 'brothers':
        man(s, 2, -132, 85, .57, 'heart')
        man(s, 1, 122, 85, .57, 'guard')
        man(s, 0, -34+32*m, 162, .77, 'point', flip=False)
        with stage():
            # Vidura unfurls the council scroll as his brothers listen.
            w = 18+117*m
            d.path(grad(0, 56, 0, 153, '#d58643', LIGHT, '#d58643'),
                   (-w, 52), (w, 52), (w, 146), (-w, 146), line=INK, w=2)
            for b in (-1, 1):
                d.stroke(gold(w*b-8, w*b+8), 17, (b*w, 45), (b*w, 157))
                d.gem(b*w, 41, .82)
            for j in range(4):
                y = 74+j*16
                d.stroke(BRONZE, 2, (-w*.78, y), (w*(.73-.13*j), y))
            d.gem(w*.67, 118, 1.58)

    elif a == 'stash':
        man(s, 0, -146+93*m, 136, .77, 'offer', tilt=.31*sin(pi*m))
        with stage():
            f = ease(u, .12, .7)
            with d.at(-58+164*f, -19+131*f*f-35*sin(pi*f), .84, f*.56):
                d.path('#c8432e', (0, -40), (-108, 47, 94, 56, 0, -40), line=GOLD, w=4)
                d.oval(0, -34, 29, 17, GOLD, INK, 2)
                for i in range(5):
                    d.gem(8*i-20, -41+6*cos(i), .8, GARNET)
            for j in range(13):
                with d.at(91+6*j, 151, 1, .53*sin(t+j)-.32*f):
                    d.path('#336443', (0, 0), (-25, -77, 7, -92, 0, -127),
                           (8, -111, 23, -51, 0, 0), line='#84ae59', w=1.8)

    elif a == 'scales':
        with stage():
            d.stroke(gold(-10, 10), 19, (0, -133), (0, 151))
            d.oval(0, 147, 67, 12, gold(-55, 47), INK, 3)
            angle = -.18+.73*m+.15*sin(3*pi*m)
            with d.at(0, -85, r=angle):
                d.stroke(INK, 14, (-115, 0), (115, 0))
                d.stroke(GOLD, 9, (-115, 0), (115, 0))
                d.gem(0, 0, 2)
                for side in (-1, 1):
                    with d.at(114*side, 0, r=-angle):
                        d.stroke(GOLD, 2, (-55, 121), (0, 0), (55, 121))
                        d.path(gold(-54, 54), (-56, 120), (56, 120), (21, 166, -21, 166, -56, 120), line=INK, w=2)
                        if side<0:
                            beetle(d, 0, 98, .74, t)
                        else:
                            for j in range(8):
                                with d.at(21*sin(j*4), 114-j*7-171*(1-ease(u, 0, .46)), 1, .93*j):
                                    d.oval(0, 0, 17, 10, None, INK, 8)
                                    d.oval(0, 0, 17, 10, None, '#86a7bb', 5)

    elif a == 'passOver':
        man(s, 1, -98, 149, .62, 'heart', mood='grief')
        man(s, 0, 87, 149, .62, 'pray')
        with stage():
            x = -98+185*ease(u, .12, .74)
            y = -77-51*sin(pi*m)+17*ease(u, .66, .96)
            with d.at(x, y, .83, -.12*sin(2*pi*m)):
                diadem(d, 'crown', GOLD)
            glint(d, x+3, y-65, .63+.21*sin(t*5))
    else:
        raise ValueError(a)
