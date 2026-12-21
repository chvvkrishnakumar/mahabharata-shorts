"""Kurukshetra. Action inserts use a common camera aperture measured in stage units."""
from math import sin, cos, pi, atan2
from performers import INK, GOLD, LIGHT, GARNET, grad, gold, arrow, bow, diadem
from props import horse, chariot, wheel, serpent, lotus, dice

EXTRA = {
    'hunter': ('bhima', '#623829', 16, 'wrap'),
    'balarama': ('bhima', '#3649a5', 0, 'wrap'),
    'yuyutsu': ('nakula', '#537938', 0, 'wrap'),
    'princeuttara': ('nakula', '#e1743e', 0, 'gem'),
    'shweta': ('arjuna', '#d9cbc0', 0, 'crown'),
    'shalya': ('king', '#875045', 0, 'crown'),
    'iravan': ('arjuna', '#187d74', 0, 'gem'),
    'alambusha': ('bhima', '#731839', 0, 'wing'),
    'shikhandi': ('nakula', '#9270ae', 0, 'wrap'),
    'dushasanason': ('bhima', '#904638', 0, 'wrap'),
    'satyaki': ('arjuna', '#8c3533', 0, 'crown'),
    'vikarna': ('nakula', '#335476', 0, 'gem'),
    'bhurishrava': ('king', '#9c3020', 0, 'silver'),
    'ghatotkacha': ('bhima', '#4e3257', 0, 'wing'),
    'dhrishtadyumna': ('arjuna', '#b65834', 0, 'crown'),
}

AQUA = '#98f8ff'
BRONZE = '#ac5624'
SKY = '#368da4'


def ease(u, start=0, end=1):
    a = min(1, max(0, (u-start)/(end-start)))
    return a*a*(3-2*a)


def man(s, i, x, y, size, pose='rest', **kw):
    """Block the figures in the same space as weapons and scenery."""
    s.actor(i, .5+x*s.k/s.w, .43+y*s.k/s.h, size, pose=pose, **kw)


def glint(d, x, y, z):
    if z <= 0:
        return
    with d.at(x, y, z):
        d.oval(0, 0, 38, 38, (1, .6, .2, .17))
        for i in range(8):
            with d.at(r=i*pi/4):
                d.path(LIGHT, (-4, 0), (0, -48 if i%2 == 0 else -25), (4, 0))
        d.oval(0, 0, 6, 6, '#ffffff')


def lamp(d, x, y, k, t, flame=1):
    with d.at(x, y, k):
        d.path(gold(-28, 27), (-32, 0), (0, 5), (32, 0), (18, 30, -18, 30, -32, 0), line=INK, w=2)
        d.gem(0, 11, .7)
        if flame > 0:
            with d.at(s=flame, r=.12*sin(t*6+x)):
                d.oval(0, -17, 29, 29, (1, .56, .08, .22))
                d.path('#ffb327', (0, 0), (-19, -6, 1, -30, -3, -45), (20, -15, 11, -1, 0, 0), line=LIGHT, w=2)
                d.oval(0, -9, 5, 10, LIGHT)


def play(s):
    d, u, t, a = s.d, s.u, s.t, s.action
    m = ease(u)
    # Leave the device transform intact for actors and use local units only for props.
    def stage():
        return d.at(s.cx, .43*s.h, s.k)

    if a == 'unbound':
        f = ease(u, .23, .82)
        with stage():
            for j in range(24):
                with d.at(0, -30, r=j*pi/12+m*.8):
                    d.path((1, .75, .3, .18+.4*f), (-10, 0), (0, -45-255*f), (10, 0))
        for j, role in enumerate(('vyasa', 'bhima', 'arjuna', 'shantanu', 'ganga', 'pandu')):
            b = j*pi/3 + .5*m
            man(s, role, 132*f*cos(b), 105*f*sin(b)+12, .19, 'open')
        man(s, 0, 0, 153, .82, 'open')
        with stage():
            for sign in (-1, 1):
                for i in range(9):
                    with d.at(sign*(9+18*i+f*202), 4-i*i*.43+f*100, 1, sign*(f*3-i*.04)):
                        d.oval(0, 0, 13, 4+i%2*3, None, INK, 6)
                        d.oval(0, 0, 13, 4+i%2*3, None, GOLD, 3.5)
            glint(d, 0, 2, 2*sin(f*pi))

    elif a == 'renounce':
        man(s, 1, 104, 147, .71, 'offer')
        man(s, 0, -77-57*m, 155, .83, 'heart', flip=u>.46, walk=ease(u, .46, .77))
        with stage():
            with d.at(-11+69*m, -5+20*m, 1.04, -.22+.32*m):
                diadem(d, 'crown', GOLD)
            glint(d, -6+69*m, -84+20*m, .56*(1-m))

    elif a == 'sixLamps':
        man(s, 0, 15, 78, .68, 'grief', mood='grief')
        with stage():
            for j in range(6):
                x = -148+54*j+22*m
                y = 118+14*sin(2*j+t)
                flame = 1-ease(u, .33, .72) if j == 5 else 1
                d.oval(x, y+15, 34+5*sin(t), 6, None, AQUA, 1.2)
                lamp(d, x, y, .8, t, flame)
                if not flame:
                    d.stroke((1, .9, .85, .6), 2, (x, y), (x+26, y-24, x-33, y-39, x+14*sin(t), y-74))

    elif a == 'secondSight':
        with stage():
            opening = .04+.96*ease(u, 0, .4)
            shape = [(-177, 0), (-61, -134*opening, 80, -134*opening, 177, 0),
                     (64, 134*opening, -112, 134*opening, -177, 0)]
            d.path(grad(0, -100, 0, 95, INK, GARNET, LIGHT), *shape, line=GOLD, w=12)
            with d.at():
                d.stroke(INK, 3, *shape)
                d.c.move_to(*shape[0])
                for p in shape[1:]:
                    d.c.curve_to(*p)
                d.c.clip()
                d.oval(50-85*m, 0, 88, 88, SKY, LIGHT, 3)
                d.oval(50-85*m, 0, 55, 55, INK, GOLD, 3)
                for sign in (-1, 1):
                    with d.at(-180+122*m, 60, .32, flip=False) if sign<0 else d.at(180-122*m, 66, .32, flip=True):
                        chariot(d, -31, -8, .8, t)
                        horse(d, 154, 0, .8, t)
                glint(d, 38-85*m, -49, .7)

    elif a == 'leavePlough':
        man(s, 0, -77+222*m, 146, .73, flip=False, walk=1)
        with stage():
            with d.at(-99, 141, .94, .45-1.49*ease(u, 0, .49)):
                d.stroke(INK, 18, (-27, 0), (0, -30), (0, -252))
                d.stroke(BRONZE, 13, (-27, 0), (0, -30), (0, -252))
                d.stroke(GOLD, 6, (0, -235), (42, -258))
                d.path(gold(-39, 65), (-36, 4), (-8, -57), (69, -18), (8, -18), line=INK, w=3)
                d.gem(0, -59)
            d.oval(-102, 151, 61, 6, (.2, .07, .1, .42))

    elif a == 'dropGandiva':
        fall = ease(u, .18, .68)
        man(s, 0, -47, 81+58*m, .65, 'grief', tilt=.31*m, mood='grief')
        with stage():
            chariot(d, 0, 178, 1.05, 0)
            with d.at(52-47*fall, -44+172*fall-7*abs(sin(pi*ease(u, .68, 1))), 1.27, -1.57*fall):
                bow(d, 0, 0, -47, True)

    elif a == 'crosswind':
        with stage():
            d.stroke(INK, 10, (101, 15), (101, 159))
            for i, col in enumerate([INK, GOLD, GARNET, LIGHT, GARNET]):
                d.oval(101, 10, 49-10*i, 52-10*i, col)
            for j in range(8):
                with d.at(-215+((u*480+71*j)%443), 101-31*j-57*m, .66, t+2*j):
                    d.path('#b4ce68', (-19, 0), (0, -24, 19, 0, 19, 0), (0, 17, -19, 0, -19, 0), line=LIGHT)
            with d.at(-245+514*u, 10-147*u*u, 1, atan2(-294*u, 514)):
                arrow(d, -118, 0, 118)

    elif a == 'stillWater':
        with stage():
            # A reflection of home disperses when the wave reaches it.
            for i in range(19):
                x = (3+23*m)*sin(1.2*i+6*t)
                y = -83+7*i
                w = 83-abs(i-5)*3 if i<11 else 5*(19-i)
                d.stroke((1, .76, .36, .75*(1-m)), 5, (x-w, y), (x+w, y))
            for j in range(4):
                r = 1+max(0, 256*u-38*j)
                d.oval(0, 53-32*m, r, r*.39, None, (.64, .96, 1, max(0, 1-r/255)), 4)
            lotus(d, 78-44*m, 89+13*sin(6*t), .4, m)

    elif a == 'waterGift':
        with stage():
            for b in (-1, 1):
                with d.at(0, 103-123*m, flip=b<0):
                    d.path(grad(0, -48, 0, 85, '#ffcd91', '#b35b41'), (0, 31), (18, 25, 57, 13, 110, 106),
                           (164, 72), (93, 13), (145, -88, 111, -70, 75, -44),
                           (85, -98, 43, -70, 6, -35), (-3, -11), line=INK, w=2)
                    for j in range(3):
                        d.stroke('#9f4c33', 2, (9+16*j, -16), (33+25*j, -55))
                    d.stroke(gold(87, 126), 13, (89, 79), (130, 41))
            d.oval(0, 79-123*m, 76, 23, SKY, AQUA, 3)
            d.oval(0, 79-123*m, 39+10*sin(6*t), 11, None, AQUA, 2)
            for j in range(9):
                d.oval((-1)**j*(41+6*j), 93-123*m+((u*2+.27*j)%1)**2*198, 3, 7, AQUA)
            glint(d, 35, 71-123*m, .62*m)

    elif a == 'fireOfTime':
        with stage():
            for j in range(25):
                with d.at(0, -23, r=pi*2*j/25-m*.68):
                    d.path('#f07822', (-18, -62), (31, -120, -33, -112, 9, -171+22*sin(t*7+j)),
                           (19, -90), line=GOLD)
            d.oval(0, -29, 92, 78, INK, LIGHT, 6)
            for sign in [-1, 1]:
                for j in range(-3, 4):
                    y = -29+sign*(73-j*j*3)
                    d.path(LIGHT, (j*20-10, y), (j*20, y-sign*(29+8*sin(5*t))), (j*20+10, y))
            for j in range(8):
                f = (1.4*u+j/8)%1
                with d.at((-1)**j*(169-169*f), 149-176*f, .35*(1-f)+.012, r=f*pi*1.3, flip=j%2==1):
                    chariot(d, 0, 0, 1, t)
            glint(d, 0, -29, .6+.24*sin(10*t))

    elif a == 'layDownArms':
        man(s, 0, -51+28*m, 142, .76, 'offer', tilt=.45*sin(m*pi))
        with stage():
            f = ease(u, .15, .67)
            with d.at(62, -17+145*f, .82, .36+1.25*f):
                d.path(grad(-9, 0, 9, 0, SKY, '#ffffff', SKY), (-8, -112), (0, -135), (8, -112), (8, 39), (-8, 39), line=INK, w=2)
                d.stroke(GOLD, 9, (0, 34), (0, 88))
                d.stroke(GOLD, 8, (-25, 36), (25, 36))
            f = ease(u, .42, .92)
            with d.at(-55-48*f, -3+97*f, .9, -3*f):
                d.oval(0, 0, 61, 61, grad(-56, 0, 59, 0, INK, SKY, INK), GOLD, 6)
                for x in (-23, 23):
                    for y in (-23, 23):
                        d.oval(x, y, 8, 8, GOLD, LIGHT)
                d.gem(0, 0, 1.5)

    elif a == 'warElephant':
        x = -109+133*m
        y = 157+4*sin(8*t)
        man(s, 0, x-11, y-151, .47, 'warn', flip=False)
        with stage(), d.at(x, y):
            for j in range(4):
                toe = (55 if j<2 else -56)+15*sin(5*t+j*pi*.55)
                d.stroke(INK, 33, (toe, -84), (toe+8, -14))
                d.stroke('#58677a', 29, (toe, -84), (toe+8, -14))
                d.stroke(GOLD, 7, (toe-5, -27), (toe+20, -27))
            d.oval(-8, -114, 103, 64, grad(0, -172, 0, -45, '#8e9fb4', '#364357'), INK, 3)
            d.path(GARNET, (-77, -173), (36, -173), (38, -103), (-31, -69), (-77, -103), line=GOLD, w=5)
            d.gem(-28, -117, 2)
            d.oval(81, -139, 57, 57, '#65798c', INK, 3)
            d.oval(47, -126, 33, 51, '#52637e', GOLD, 2)
            d.oval(104, -146, 6, 6, INK, LIGHT)
            d.stroke(GOLD, 9, (72, -187), (105, -166), (133, -166))
            d.gem(114, -165, 1.2)
            for c, width in [(INK, 28), ('#697e92', 23)]:
                d.stroke(c, width, (117, -118), (134, -78, 120, -6, 170, -38-37*m))
            d.path(LIGHT, (83, -108), (112, -79, 157, -79, 169, -117), (149, -91, 110, -109, 83, -118), line=INK)

    elif a == 'raptor':
        fall = ease(u, .56, 1)
        man(s, 0, -39+33*m, 143+30*fall, .59, 'shield', tilt=-1.3*fall)
        with stage():
            for b in (-1, 1):
                serpent(d, b*(74+172*ease(u, .3, 1)), 76, .51, t, flip=b>0)
            with d.at(98-191*m, -139+125*sin(m*2.63), .6+.43*m):
                for b in (-1, 1):
                    with d.at(flip=b<0, r=b*(.46*sin(t*8)-.24)):
                        for j in range(7):
                            with d.at(13, -7, 1, j*.12):
                                d.path('#41213c', (-12, 0), (4, -62, 151, -62, 168-10*j, -53),
                                       (120, -8, 18, -7, -12, 0), line=GOLD, w=1.6)
                d.oval(0, 2, 32, 42, '#7d2531', GOLD, 2)
                d.oval(-11, -4, 26, 25, INK, GOLD, 3)
                d.path(GOLD, (-24, -6), (-62, -4, -47, 26, -41, 26), (-32, 9), (-9, 11))
                d.oval(-21, -9, 6, 5, GARNET, LIGHT, 2)

    elif a == 'leapCharge':
        jump = ease(u, 0, .55)
        x, y = -130+202*m, 69+88*jump-66*sin(jump*pi)
        man(s, 1, 138, 143, .55, 'open')
        man(s, 0, x, y, .55, 'lift', tilt=.16+.22*sin(pi*jump), flip=False, walk=1)
        with stage():
            chariot(d, -185-77*m, 154, .66, -.5*t)
            wheel(d, x+57, y-174, .47, -.7*t)

    elif a == 'changeRanks':
        man(s, 0, 134, 133, .65, 'point')
        man(s, 2, -33-90*m, 71, .53, 'aim', flip=False)
        man(s, 1, -144+160*m, 145, .67, 'guard', flip=False, walk=sin(pi*m))
        with stage():
            with d.at(79+41*m, -1+78*m, .5, -1.64*m, flip=True):
                bow(d, 0, 0, -47, True)

    elif a in ('arrowBed', 'restingWarrior', 'pillow', 'spring', 'lastWatch'):
        fall = ease(u, .05, .62) if a == 'arrowBed' else 1
        if a == 'lastWatch':
            man(s, 0, 188-158*m, 38, .52, 'heart', walk=1, flip=True)
        if a == 'spring':
            man(s, 0, 104, 73, .58, 'release', flip=True)
        with stage():
            for j in range(19):
                with d.at(-90+j*11, 154, .63, -1.57+.06*sin(j*6.5)):
                    arrow(d, 0, 0, 119+4*sin(j))
            if a in ('pillow', 'spring', 'lastWatch'):
                for j in range(3):
                    f = ease(u, .03+j*.25, .46+j*.25) if a == 'pillow' else 1
                    with d.at(-155+16*j+90*(1-f), 158-260*(1-f), .78, 1.94):
                        arrow(d, -111, 0, 111)
        # Rotate the whole body around its hip. The final pose rests on the arrow tips.
        bob = -7*sin(3*pi*ease(u, .62, 1))*(1-u) if a == 'arrowBed' else 0
        with d.at(s.cx, .43*s.h+(50*fall-94*(1-fall)+bob)*s.k, r=-1.57*fall):
            with d.at(-s.cx, -.43*s.h):
                man(s, 1 if a in ('spring', 'lastWatch') else 0, 0, 99, .66, 'heart', mood='quiet')
        with stage():
            if a == 'spring':
                f = ease(u, 0, .29)
                with d.at(48-186*f, -68+214*f, .56, 2.29):
                    arrow(d, -115, 0, 115)
                q = ease(u, .29, .77)
                if q:
                    path = [(-163, 149), (-202, 149-147*q, -125, 149-158*q, -107, 149-103*q)]
                    d.stroke(SKY, 12, *path)
                    d.stroke(AQUA, 5, *path)
                    for j in range(11):
                        b = (t+j*.17)%1
                        d.oval(-145+28*cos(4*j), 141-135*q*sin(pi*b), 2.3, 4.1, AQUA)
            if a == 'lastWatch':
                lamp(d, -126, -40, 1, t, 1-ease(u, .37, .94))
                d.stroke(GOLD, 7, (-126, -24), (-126, 12))
                d.oval(-126, 12, 20, 4, GOLD)
                d.oval(0, 0, 720, 470, (.04, .06, .18, .35*m))

    elif a == 'decoy':
        man(s, 2, -135, 38, .55, 'warn')
        man(s, 1, 116-152*ease(u, .4, 1), 54, .58, 'drawSword', flip=True, walk=m)
        man(s, 0, -119+390*m, 137, .58, 'aim', flip=False, walk=1)
        with stage():
            horse(d, 17+390*m, 167, .64, t)
            chariot(d, -119+390*m, 175, .63, t)
            with d.at(147-200*m, 102, .68, 2.97):
                arrow(d, 0, 0, 145)

    elif a == 'chakravyuha':
        # Each ring exposes its seam exactly when the gold attacker reaches it.
        with stage():
            for j, radius in enumerate((148, 111, 74, 37)):
                n = 30-6*j
                phase = (u-(180-radius)/180)*(-1)**j*2.8
                gap = .47*max(0, 1-abs(phase)*2.1)
                d.oval(0, 0, radius, radius, None, (1, .82, .44, .45), 1.8)
                for b in range(n):
                    theta = phase+gap+(2*pi-2*gap)*(b+.5)/n
                    with d.at(-radius*cos(theta), radius*sin(theta), 1, -theta):
                        d.stroke(GOLD, 3, (-18, 0), (8, 0))
                        d.oval(0, 0, 9, 9, GARNET, GOLD, 1.7)
                        d.oval(0, 0, 4, 4, INK)
            x = -180+180*u
            d.stroke(LIGHT, 2, (x-36, 0), (x, 0))
            d.oval(x, 0, 14, 14, SKY, LIGHT, 3)
            d.gem(x, 0, 1.3, GOLD)
            glint(d, x, 0, .35+.27*sin(t*7))
            for y in (-28, 28):
                d.oval(-207+41*ease(u, 0, .33), y, 10, 10, SKY, LIGHT, 2)

    elif a == 'wrenchAxle':
        f = ease(u, .2, .84)
        man(s, 0, -45-13*f, 142, .67, 'lift', flip=False, v=f, tilt=.24*(1-f))
        with stage():
            with d.at(140, 117, .68, .37):
                chariot(d, 0, 0, 1, .45)
            wheel(d, 60-77*f, 86-214*f, .73, -2*f)
            glint(d, 60, 86, .91*sin(pi*ease(u, .16, .37)))

    elif a == 'sunWall':
        with stage():
            d.oval(0, -47-60*m, 57, 57, LIGHT, GOLD, 4)
            for row in range(3):
                for j in range(12):
                    x = (1 if j%2 else -1)*(18+34*(j//2)+170*(1-ease(u, .14*row, .65+.15*row)))
                    y = 51+47*row
                    d.stroke(INK, 5, (x, y), (x, y-103))
                    d.path(GARNET, (x, y-103), (x+33, y-100+7*sin(t*5+j)), (x, y-84), line=GOLD)
                    d.oval(x, y, 19, 36, INK, GOLD, 2)
                    d.gem(x, y, .94)
        man(s, 0, -94, 167, .54, 'aim')

    elif a == 'quiverRoof':
        man(s, 0, -107, 157, .58, 'aim')
        with stage():
            for j in range(10):
                f = ease(u, j*.07, .29+j*.07)
                with d.at(-36+(38+j*15)*f, -14+153*f, .87, 1.48):
                    arrow(d, -189, 0, 189)
                with d.at(-36+(38+j*15)*f, -14-62*f, .52, .77):
                    arrow(d, 0, 0, 156)
            for j in range(6):
                z = (2*u+j/6)%1
                with d.at(211-160*z, -182+132*z, .54, 2.49):
                    arrow(d, -129, 0, 129)
            glint(d, 51, -50, .42*abs(sin(t*8)))

    elif a == 'pool':
        with stage():
            f = ease(u, 0, .27)
            with d.at(-126+137*f, -165+227*f, 1, 1.03):
                arrow(d, -135, 0, 135)
            q = ease(u, .22, .9)
            d.oval(11, 66, 1+151*q, 1+59*q, grad(0, 8, 0, 125, SKY, '#19556c'), AQUA, 4)
            for j in range(25):
                b = (t*.85+j*.23)%1
                d.oval(11+137*q*b*sin(j*5), 61-605*q*b*(1-b)+j, 2, 5, AQUA)
            horse(d, -182+78*m, 110, .58, t*.66)

    elif a == 'conchCall':
        man(s, 1, 129, 153, .61, 'heart', flip=True)
        with stage():
            for j in range(4):
                f = (u*1.7+j*.25)%1
                d.oval(-86, -46, 262*f+1, 163*f+1, None, (1, .84, .46, .83*(1-f)), 4)
            with d.at(-97, -28, 1, -.4*sin(pi*m)):
                d.path(grad(-69, 0, 23, 0, '#ffba69', LIGHT, '#ffffff'), (-73, 46), (-22, 34, -48, -65, 25, -61),
                       (62, -65, 72, 0, 47, 11), (10, 33, -17, 7, -73, 46), line=GOLD, w=3)
                d.stroke(BRONZE, 4, (29, -60), (-16, -75, -14, 9, 29, 5), (64, -7, 36, -54, 14, -33),
                         (4, -14, 33, -9, 27, -24))
                d.gem(-43, 24, .83)

    elif a == 'costOfVow':
        man(s, 1, 26, 173, .58, 'heart', tilt=1.48, mood='asleep')
        man(s, 0, -46, 134, .72, 'grief', tilt=.31*m, mood='grief')
        with stage():
            # The bow sinks as Bhima's tear drops onto the shaft.
            with d.at(-104+16*m, 36+65*m, .68, -1.15*m):
                bow(d, 0, 0, -47, True)
            f = ease(u, .14, .84)
            d.oval(-18+25*f, -84+134*f*f, 4, 8-5*f, AQUA, '#ffffff')
            glint(d, 7, 50, .45*sin(pi*ease(u, .84, 1)))

    elif a == 'disarm':
        man(s, 0, -147, 111, .52, 'release', v=ease(u, .05, .58), flip=False)
        f = ease(u, .44, 1)
        man(s, 1, 109+18*f, 151, .73, 'guard', tilt=.31*f, flip=True)
        with stage():
            with d.at(42+98*f, -36-74*sin(pi*f)+95*f*f, 1, -.25+5*f):
                d.path(grad(-9, 0, 11, 0, SKY, '#ffffff', SKY), (-9, 13), (-6, -99), (0, -120),
                       (10, -99), (10, 13), line=INK, w=2)
                d.stroke(GOLD, 8, (0, 13), (0, 52))
                d.stroke(GOLD, 7, (-24, 11), (24, 11))
                d.gem(0, 11)
            arrow(d, -176+354*u, -30, 74)
            glint(d, 38, -30, 1.37*sin(pi*ease(u, .37, .62)))

    elif a in ('veilSun', 'returnLight'):
        veil = m if a == 'veilSun' else 1-ease(u, .33, .95)
        with stage():
            for j in range(28):
                with d.at(22, -95, r=j*pi/14+.39*m):
                    d.path((1, .84, .36, .45), (-13, -43), (0, -97+10*sin(j)), (13, -43))
            d.oval(22, -95, 57, 57, LIGHT, GOLD, 3)
            d.oval(22+149*(1-veil), -95, 62, 62, '#182037', INK, 2)
            d.oval(0, 0, 690, 390, (.04, .06, .16, .78*veil))
        if a == 'veilSun':
            man(s, 0, -80, 156, .74, 'lift', v=m, flip=False)
        else:
            man(s, 0, -144, 154, .58, 'release', v=m, flip=False)
            man(s, 1, 113, 144, .56, 'open', tilt=.59*ease(u, .7, 1))
            with stage():
                arrow(d, -121+156*ease(u, .18, .78), -5, 75)
                glint(d, 102, -6, .97*sin(pi*ease(u, .68, .91)))

    elif a == 'phantoms':
        for j in (-2, -1, 1, 2, 0):
            x = 75*j*m
            man(s, 0, x, 141-35*abs(j)-27*sin(m*pi), .79-.14*abs(j), 'open', tilt=j*.13*m)
        with stage():
            for j in range(28):
                b = j*2.39+u*5
                d.gem(175*m*cos(b), 138*m*sin(b), .61+.29*sin(t*3+j), SKY)

    elif a == 'singleSpear':
        f = ease(u, .1, .57)
        q = ease(u, .57, 1)
        man(s, 0, -138, 138, .55, 'point', flip=False)
        man(s, 1, 85, 146+44*q, .81, 'shield', tilt=1.44*q)
        with stage():
            with d.at(-64+145*f-81*q, 3-37*f-226*q, .83, -.25-1.64*q):
                d.stroke((1, .5, .09, .4), 27, (-164, 0), (0, 0))
                d.stroke(GOLD, 9, (-157, 0), (0, 0))
                d.path(LIGHT, (-49, 0), (-32, -16), (15, 0), (-32, 16), line=GOLD, w=3)
                glint(d, 2, 0, 1.17)
            glint(d, 81, -34, 2*sin(pi*ease(u, .48, .74)))

    elif a == 'touchDust':
        f = ease(u, .22, .68)
        man(s, 0, 0, 22+65*f, .59, 'heart', mood='grief')
        with stage():
            d.oval(0, 156, 108+53*f, 11, (.07, .04, .03, .51))
            chariot(d, 0, 91+65*f, .97, .02*t)
            q = ease(u, .61, 1)
            for j in range(27):
                x = (-1)**j*(59+q*(37+j*3))
                d.oval(x, 154-(25+j)*sin(pi*q), 2+11*q, 1+6*q, (.94, .71, .44, .84*q*(1-q)*4))

    elif a == 'flamingRain':
        man(s, 0, -17, 156, .62, 'aim', flip=False, v=m)
        with stage():
            for j in range(19):
                if u*22 < j:
                    continue
                f = (u*2.11-j/11)%1
                with d.at((j%7-3)*52+46*(1-f), -214+431*f, .62, 1.78):
                    d.path('#ee461e', (-153, 0), (-22, -14), (4, 0), (-22, 15))
                    arrow(d, -99, 0, 99)
                    glint(d, 2, 0, .64)

    elif a == 'swerve':
        q = sin(pi*m)
        x, y = -126+120*m, 92+55*q
        man(s, 1, x-47, y-27, .5, 'aim', flip=False, tilt=-.18*q)
        man(s, 0, x+21, y-25, .5, 'pull', flip=False, tilt=-.31*q)
        with stage():
            chariot(d, x, y+16, .64, t)
            horse(d, x+156, y+14, .65, t)
            d.stroke(GOLD, 3, (x+54, y-122), (x+231, y-100))
            with d.at(252-540*u, -85, 1, pi):
                arrow(d, 0, 0, 104)

    elif a == 'vengeance':
        q = ease(u, .48, .86)
        man(s, 1, 51+37*q, 145+45*q, .61, 'shield', tilt=1.42*q)
        man(s, 0, -156+117*ease(u, 0, .54), 147, .74, 'strike', walk=1-q, v=ease(u, 0, .6))
        with stage():
            for j in range(12):
                with d.at(47, 18, r=j*pi/6):
                    d.stroke((1, .82, .41, sin(pi*q)), 4, (0, 19+55*q), (0, 19+131*q))
            glint(d, 47, 18, 1.89*sin(pi*q))

    elif a == 'pressEarth':
        q = ease(u, .13, .68)
        man(s, 0, 47, 52+69*q, .51, 'push', flip=False, tilt=.33*q)
        man(s, 1, -51, 57+69*q, .59, 'aim', flip=False)
        with stage():
            chariot(d, 0, 103+69*q, .9, .12*m)
            d.path('#56313a', (-273, 112), (0, 91), (273, 110), (281, 218), (-273, 218), line=BRONZE, w=4)
            for j in range(14):
                d.oval((-1)**j*(67+q*(45+4*j)), 107-33*sin(q*pi)*abs(sin(j)), 7, 5, BRONZE)
            with d.at(314-208*m, -111, .71, pi):
                arrow(d, -171, 0, 171)

    elif a == 'crownStrike':
        # The detachable crown clears the archer's head on the now-lowered cart.
        man(s, 0, 23, 207, .83, 'guard', flip=False)
        with stage():
            q = ease(u, .32, 1)
            with d.at(24-218*q, -74-75*sin(pi*q)+173*q*q, .98, -5*q):
                diadem(d, 'crown', GOLD)
            with d.at(196-523*u, -119, 1, pi):
                arrow(d, -114, 0, 114)
                d.stroke('#68d87c', 4, (-93, -1), (-59, -26, -56, 26, -20, 0))
            glint(d, 19, -121, 1.15*sin(pi*ease(u, .23, .43)))

    elif a == 'sunkenWheel':
        strain = sin(pi*ease(u, .27, .92))
        man(s, 0, -67-19*strain, 156, .81, 'pull', tilt=.43-.29*strain, flip=False, v=strain)
        with stage():
            wheel(d, 54, 51+61*ease(u, 0, .37)-15*strain, 1.16, -.34*strain-.48*m)
            d.path(grad(0, 99, 0, 168, '#915130', '#492331'), (-185, 143), (-12, 151, 11, 81, 68, 109),
                   (132, 99, 133, 134, 192, 111), (193, 182), (-185, 182), line=BRONZE, w=3)
            for j in range(12):
                d.oval(61+(-1)**j*(34+8*j)*strain, 117-28*strain*abs(cos(j)), 5, 3, '#b36d34')

    elif a == 'lastThrow':
        man(s, 0, -134, 85, .55, 'release', flip=False, v=m)
        q = ease(u, .44, .98)
        man(s, 1, 71, 108+58*q, .64, 'guard', tilt=1.52*q)
        with stage():
            for j in range(3):
                f = ease(u, .1+j*.12, .51+j*.12)
                arrow(d, -113+120*f+86*q, -50+18*j+41*q, 65)
            dice(d, 55-51*q, 31+95*q, .49, q)
            glint(d, 53, 3, .88*sin(pi*q))

    elif a in ('stillLake', 'lakeMace'):
        rise = a == 'lakeMace'
        q = m if rise else 1-m
        y = 370-174*q
        man(s, 0, -9, y, .78, 'hold' if rise else 'open', flip=False)
        with stage():
            if rise:
                with d.at(33, y-173, .94, -.7):
                    d.stroke(INK, 15, (0, 50), (0, -130))
                    d.stroke(GOLD, 10, (0, 50), (0, -130))
                    d.oval(0, -105, 35, 44, gold(-35, 35), INK, 3)
                    for j in (-13, 0, 13):
                        d.stroke(BRONZE, 3, (0, -148), (j*2, -125, j*2, -86, 0, -62))
                    d.gem(0, -104)
            d.path(grad(0, 54, 0, 219, SKY, '#143856'), (-630, 58), (630, 58), (630, 382), (-630, 382))
            for j in range(8):
                r = 1+((u*1.7+.125*j)%1)*245
                d.oval(-14, 56+j*6, r, r*.072, None, (.62, .97, 1, q*(1-r/248)), 3)
            for j in range(28):
                b = (u*2.3+.131*j)%1
                d.oval((-1)**j*(32+88*b), 61-97*sin(pi*b)*sin(pi*q), 2, 4, (.7, .97, 1, sin(pi*q)))
    else:
        raise ValueError(a)
