"""Kurukshetra to Naimisha. Custom blocking and cutaways for chapters 141–175."""
from math import sin, cos, pi
from performers import INK, LIGHT, GOLD, GARNET, gold, grad, arrow, bow, diadem, warrior
from props import cradle, serpent, lotus

EXTRA = {
    'balarama': ('bhima', '#3649a5', 0, 'wrap'),
    'kripa': ('king', '#a2692f', 0, 'silver'),
    'kritavarma': ('bhima', '#853e38', 0, 'wrap'),
    'dhrishtadyumna': ('arjuna', '#b65834', 0, 'crown'),
    'charioteer': ('king', '#562e56', 0, 'wrap'),
    'babruvahana': ('nakula', '#158176', 0, 'crown'),
    'yadava': ('nakula', '#d38e37', 0, 'wrap'),
    'samba': ('nakula', '#c45748', 0, 'gem'),
    'satyaki': ('arjuna', '#8c3533', 0, 'crown'),
    'jara': ('arjuna', '#7a502a', 0, 'wrap'),
    'indra': ('king', '#4d96ac', 17, 'crown'),
    'dharma': ('king', '#be6f32', 0, 'silver'),
    'guide': ('nakula', '#a4b9da', 0, 'wing'),
    'shringin': ('nakula', '#ac5724', 0, 'sage'),
    'jaratkaru': ('madri', '#388275', 0, 'hair'),
    'ugrashrava': ('king', '#903821', 0, 'sage'),
    'sindhuChild': ('nakula', '#aa8338', 0, 'child'),
}
STEEL = '#7592a5'
WAVE = '#94edf2'


def phase(u, start, end):
    p = min(1, max(0, (u-start)/(end-start)))
    return p*p*(3-2*p)


def stage(s, size=1, y=.44):
    return s.d.at(s.cx, s.h*y, s.k*size)


def flash(d, x, y, p, color=LIGHT, count=12, radius=85):
    if 0 < p < 1:
        with d.at(x, y):
            for i in range(count):
                with d.at(r=i*2*pi/count):
                    reach = radius*(1+.21*sin(i*11))
                    d.path(color, (-4*(1-p), -p*reach*.7), (0, -p*reach),
                           (4*(1-p), -p*reach*.7))


def hands(d, x, y, angle=0, flip=False, skin='#c37348'):
    with d.at(x, y, 1, angle, flip):
        d.path(skin, (-200,-25), (-35,-21), (-12,-44,8,-41,33,-55),
               (52,-55,32,-37,24,-31), (85,-42), (102,-42,100,-29,84,-25),
               (107,-26,107,-11,86,-10), (99,-8,91,4,78,6),
               (87,14,60,20,24,25), (-200,32), line=INK, w=2)
        for i in range(3):
            d.stroke('#90412d', 2, (55,-18+13*i), (85-5*i,-25+15*i))
        for i in (-52,-42,-27):
            d.stroke(GOLD, 7, (i,-24), (i+4,26))
            d.stroke(LIGHT, 2, (i,-24), (i+4,26))
        d.gem(-40, 1, 1.45)


def war(s):
    d, u, p = s.d, s.u, s.move
    if s.action == 'signalThigh':
        with stage(s):
            d.path(grad(-93,0,89,0,INK,'#3760b1',INK), (-90,-189),(72,-189),
                   (110,120),(9,162),(-100,140), line=GOLD, w=5)
            for x in (-53,-20,16):
                d.stroke('#122a59',4,(x,-160),(x+37,121))
            hit = phase(u,.15,.41) - .55*phase(u,.53,1)
            hands(d, -155+112*hit, -120+148*hit, .39)
            flash(d, 37, 64, phase(u,.4,.77))
    elif s.action == 'lowBlow':
        a, b = phase(u,.09,.52), phase(u,.51,.93)
        with stage(s,.74,.73):
            warrior(d,'bhima',-151+33*a,0,1,False,s.t,a,'hold',feel='rage')
            with d.at(123+38*b, -148+88*b, 1, b*.68):
                warrior(d,'duryodhana',0,148,1,True,s.t,b,'open',feel='fear')
            with d.at(-66+33*a,-216,1,-1.35+1.94*a+.14*b):
                d.stroke(INK,17,(-43,0),(174,0))
                d.stroke(GOLD,12,(-43,0),(174,0))
                d.oval(177,0,45,40,gold(138,216),INK,3)
                for y in (-24,-11,11,24):
                    d.stroke('#98421c',3,(146,y),(168,y*1.33,194,y*1.33,207,y))
                d.gem(178,0,2)
            flash(d,112,-110,phase(u,.46,.79),radius=128)
    elif s.action == 'raisePlough':
        with stage(s,.87,.74):
            warrior(d,'balarama',-59,0,1,False,s.t,p,'hold',feel='rage')
            lift = phase(u,.06,.66)
            with d.at(-5,-217,1,.47-1.46*lift+.16*phase(u,.74,.97)):
                d.stroke(INK,20,(-94,0),(190,0))
                d.stroke('#ab5531',14,(-94,0),(190,0))
                for x in (-87,-75,57,65,132,140):
                    d.stroke(GOLD,5,(x,-8),(x,8))
                d.path(grad(123,0,202,0,INK, WAVE,STEEL),(150,-15),(194,-20),
                       (185,77,159,94,108,104),(143,75,154,35,150,-15),line=INK,w=3)
                d.gem(173,9,1.7)
    elif s.action == 'owlRaid':
        with stage(s):
            d.stroke('#472336',20,(-389,109),(-80,52,72,100,334,13))
            for x in (-99,-26,59,127):
                fall = phase(u,.46+x*.0016,.78+x*.0016)
                with d.at(x-17*fall, 45-x*.1+213*fall**2, 1, -3*fall):
                    d.oval(0,0,28,17,INK)
                    d.oval(-16,-11,13,14,INK)
                    d.path('#74748d',(-26,-14),(-42,-9),(-24,-6))
                    d.path('#384163',(0,-8),(43,12),(8,10))
            with d.at(-241+476*p, -138+149*sin(pi*p), 1, -.32*cos(pi*p)):
                for side in (False,True):
                    with d.at(flip=side,r=(1 if side else -1)*.53*sin(12*u)):
                        d.path('#b37948',(4,4),(45,-54,83,-70,142,-87),
                               (103,-36),(126,-47),(89,-11),(98,-13),
                               (52,18,24,20,4,4),line=INK,w=3)
                        for x in (42,61,80):
                            d.stroke(GOLD,4,(x,-29),(x+26,-46))
                d.oval(0,0,36,46,'#c4935e',INK,3)
                for x in (-14,14):
                    d.oval(x,-10,17,22,LIGHT)
                    d.oval(x,-9,10,11,'#ee8e13',INK,2)
                    d.oval(x,-7,6,7,INK)
                d.path(INK,(-7,4),(7,4),(0,21))
    elif s.action == 'flock':
        with stage(s):
            # Daylight flock converges from both sides, flushing the lone owl.
            for i in range(11):
                pursuit = phase(u, i*.027, .61+i*.038)
                x = (-1)**i*(226-191*pursuit)+63*p
                y = 123*sin(17*i)*(1-.56*pursuit)-101*pursuit+81
                with d.at(x,y,.78,flip=i%2==0):
                    d.oval(0,0,23,11,INK)
                    d.oval(16,-8,10,10,INK)
                    d.oval(18,-10,2,2,LIGHT)
                    d.path('#cc8643',(23,-10),(36,-7),(24,-4))
                    with d.at(r=.81*sin(15*u+i)):
                        d.path('#2a2743',(4,-1),(-24,-55),(-26,-39),(-44,-48),(-21,-6),
                               line=INK,w=2)
            with d.at(8+126*p,64-251*p,1,-.65):
                d.oval(0,0,28,36,'#c0976d',INK,2)
                for x in (-10,10):
                    d.oval(x,-8,12,13,GOLD)
                    d.oval(x+3,-9,5,7,INK)
                    d.stroke('#a47143',15,(2*x,0),(x*5,33*sin(13*u)))
    elif s.action == 'snuffLamps':
        with stage(s):
            for i in range(5):
                out = phase(u,.04+i*.16,.29+i*.16)
                with d.at((i-2)*70,68-29*(i%2)):
                    d.path('#531c2c',(-41,-7),(-33,46,27,36,38,-7),line=GOLD,w=3)
                    d.oval(0,-8,39,8,'#c54e19',LIGHT,1.4)
                    if out < 1:
                        flame(d,0,-11,(1-out)*.77,s.t+i)
                    if out > 0:
                        d.stroke((.9,.78,.67,.52*out),4,(0,-11),(35*out,-53,-33,-66,32*out,-106*out-12))
    else:
        raise ValueError(s.action)


def flame(d,x,y,size,t):
    with d.at(x,y,size):
        d.oval(0,-35,58,79,(1,.47,.06,.17))
        tip = 19*sin(t*7)
        d.path('#f76617',(0,0),(-51,-9,1,-64,tip,-116),(9,-55,51,-22,0,0))
        d.path(LIGHT,(0,0),(-30,-10,3,-37,tip/2,-60),(24,-28,18,-9,0,0))


def orb(d, x, y, size, color):
    with d.at(x,y,size):
        for radius in (63,48,40):
            d.oval(0,0,radius,radius,(1,.81,.5,.21))
        d.oval(0,0,29,29,color,LIGHT,2)
        d.gem(0,0,2.1,LIGHT)
        d.oval(-11,-11,6,6,'#ffffff')


def palace(d,x,y,size,t):
    with d.at(x,y,size):
        for i,h in enumerate((61,91,73,151,79,103,59)):
            with d.at((i-3)*44,0):
                d.path(grad(-20,0,24,0,'#753533',GOLD,'#9b542c'),
                       (-23,0),(-23,-h),(0,-h-37),(23,-h),(23,0),line=INK,w=2)
                d.stroke(LIGHT,4,(-24,-h),(24,-h))
                d.stroke(GOLD,2,(0,-h-32),(0,-h-63))
                d.path(GARNET,(1,-h-63),(26,-h-58+5*sin(t*6+i)),(1,-h-49))
                d.oval(0,-h+26,7,14,INK)
                d.oval(1,-h+26,3,9,LIGHT)


def surf(d, y, t):
    d.path(grad(0,y,0,y+80,'#499398','#153451'),(-570,y),(570,y),(570,282),(-570,282))
    for j in range(7):
        x = 18*sin(3*t+j)
        for i in range(-9,10):
            a, b = x+i*64, y+13*j+6*sin(i+j)
            d.stroke(WAVE if not j else '#629ea7', 3, (a,b),(a+19,b+8,a+36,b+8,a+51,b))


def reckoning(s):
    d, u, p = s.d,s.u,s.move
    if s.action == 'haltAstras':
        s.actor(0,.5,size=.76,pose='open',mood='focus')
        with stage(s):
            for side,color in ((-1,GARNET),(1,'#139bce')):
                x = side*(319-221*phase(u,0,.56)+17*phase(u,.64,.94))
                for j in range(-2,3):
                    d.stroke(color,7,(x+side*297,73*j),(x+65*side,43*j),(x,0))
                orb(d,x,0,.77,color)
                flash(d,x,0,phase(u,.37,.91),count=17,radius=61)
    elif s.action == 'recallBolt':
        s.actor(0,.28,size=.72,pose='pull',mood='focus')
        a = phase(u,.07,.89)
        x = .28*s.w+40*s.k
        with d.at(x+(.89*s.w-x)*(1-a),s.base-s.k*(150+96*sin(a*pi)),s.k*(1-.71*a),pi):
            arrow(d,-117,0,117)
            orb(d,0,0,.82,WAVE)
    elif s.action == 'yieldJewel':
        with stage(s):
            hands(d,-82-p*127,-57,.31)
            hands(d,137-p*105,129-p*72,-.14,True)
            with d.at(-38+37*p,-73+79*p*p,1,.3-p*.76):
                d.gem(0,0,5.5)
                flash(d,0,0,p)
    elif s.action == 'crushIron':
        s.actor(0,.5,size=.9,pose='heart',mood='grief',tilt=.17*p)
        with stage(s):
            snap = phase(u,.4,.86)
            for left in (False,True):
                with d.at((1-2*left)*54*snap,24+131*snap**2,1,(1-2*left)*.79*snap,left):
                    d.path(grad(0,0,71,0,STEEL,'#c7e0ef',INK),(0,-88),(46,-73),
                           (39,-18),(82,6),(57,88),(0,95),(-13,51),(7,7),(-7,-33),line=INK,w=2)
                    d.stroke(INK,6,(13,-41),(28,-45))
                    d.stroke(LIGHT,2,(20,-39),(26,-41))
                    d.path(INK,(13,-14),(31,-7),(20,-6))
                    d.stroke(GOLD,5,(9,46),(49,21))
                hands(d,(-1 if left else 1)*(153-59*phase(u,.01,.42)+27*snap),
                      41+19*snap,.0,not left)
            flash(d,0,20,phase(u,.34,.65),WAVE)
    elif s.action == 'seaCity':
        with stage(s):
            palace(d,0,70,1,s.t)
            surf(d,70+6*sin(s.t),s.t)
            flash(d,11,-87,p)
    elif s.action == 'curseClock':
        with stage(s):
            d.oval(0,0,144,144,INK,GOLD,3)
            for i in range(36):
                with d.at(r=i*pi/18):
                    d.gem(0,-122,1.53,GARNET if i<36*p else GOLD)
            with d.at(r=p*pi*2):
                d.path(GOLD,(-7,13),(0,-116),(7,13))
            d.oval(0,0,36,36,INK,GOLD,5)
            d.gem(0,0,2.7)
    elif s.action == 'waterOffering':
        with stage(s):
            for side in (-1,1):
                hands(d,side*(87+27*p),-74+22*p,side*(-.23-.19*p),side>0)
            for i in range(27):
                v = (i*.383+u*.99)%1
                x = (12+32*p)*sin(31*i)
                d.oval(x,-34+178*v*v,3,5+5*v,WAVE)
                if v>.72:
                    d.oval(x,138,3+114*(v-.72),2+15*(v-.72),None,WAVE,1.5)
    elif s.action == 'coronate':
        s.actor(0,.5,size=.69,pose='pray',mood='focus')
        with d.at(s.cx,s.base-s.k*(226+104*(1-p)),s.k*.69):
            for side in (-1,1):
                hands(d,side*(114+146*phase(u,.8,1)),-41,0,side>0)
            diadem(d,'crown',GARNET)
    else:
        raise ValueError(s.action)


def bedside(d, t, u, speaking=False):
    """A low cot of shafts, points set just beneath the reclining figure."""
    for i in range(20):
        with d.at(-160+17*i, 136, 1, -pi/2+.032*sin(i*17)):
            arrow(d,0,0,97+6*cos(i))
    with d.at(168,8,.9,-pi/2):
        warrior(d,'elder',0,0,1,False,t,u,'heart' if speaking else 'rest',
                speech=abs(sin(9*t))*.7 if speaking else 0)


def instruction(s):
    d,p,u = s.d,s.move,s.u
    if s.action == 'petalsAtBed':
        with stage(s):
            bedside(d,s.t,u)
            for i in range(11):
                with d.at(-177+34*i+51*p, -151+225*((.53*i+u)%1),1,i+5*p):
                    d.oval(0,0,5,10,'#f49389')
    elif s.action == 'firstDuty':
        # The king folds to the ground beside his grandfather.
        with stage(s):
            warrior(d,'yudhishthira',84,79,.62,True,s.t,p,'pray',bend=p,nod=.2*p)
            with d.at(-55,57,.75):
                bedside(d,s.t,u)
    elif s.action == 'heartLesson':
        with stage(s):
            with d.at(97,52,1.18):
                bedside(d,s.t,u)
            for i in range(3):
                a = (u*2+i/3)%1
                d.oval(42,41,10+55*a,10+55*a,None,(1,.73,.27,1-a),3)
            d.gem(42,41,1.8+.19*sin(u*13))
    elif s.action == 'arrowsDetail':
        with stage(s):
            with d.at(0,0,.91):
                bedside(d,s.t,u)
            for i in range(9):
                with d.at(-119+i*31, 36, 1, -pi/2+.12*(1-p)*sin(i+s.t*8)):
                    arrow(d,-120,0,121)
    elif s.action == 'recount':
        with stage(s):
            with d.at(41,48,1.1):
                bedside(d,s.t,u,True)
            cradle(d,47,-87,.57,s.t,'#b54543')
    elif s.action == 'askRefuge':
        s.actor(0,.68-.09*p,.64,.56,pose='pray',tilt=.27*p)
        with stage(s):
            with d.at(-42,48,.75):
                bedside(d,s.t,u)
    elif s.action == 'prayerBeads':
        with stage(s):
            with d.at(0,16,1,.17*sin(s.t)):
                d.oval(0,0,108,120,None,GOLD,3)
                for i in range(36):
                    a = i*pi/18+p*1.4
                    x,y = 108*sin(a),120*cos(a)
                    d.oval(x,y,9,11,gold(x-9,x+9),INK,1.25)
                    if i==0:
                        d.gem(x,y,2.1)
                    if y < -112:
                        flash(d,x,y,(1+sin(15*u))*.5,radius=40)
                lotus(d,0,53,.6,p)
            hands(d,-102,-118+7*sin(17*u),.14)
    else:
        raise ValueError(s.action)


def mongoose(d,x,y,angle,change):
    with d.at(x,y,.79,angle):
        fur = grad(0,-22,0,20,'#b48554','#836449','#433334')
        gilt = gold(-37,41)
        d.stroke(fur,16,(-26,0),(-118,4,-128,-53,-154,-5))
        for a in (-43,32):
            d.stroke(fur,12,(a,3),(a+7,31),(a+18,32))
        d.oval(0,0,66,28,fur,INK,2)
        with d.at(51,-26):
            d.path(fur,(-23,7),(-9,-45,18,-27,29,-9),(53,4),(27,16),(0,24),line=INK,w=2)
            d.oval(-3,-19,8,10,'#95644a',INK)
            d.oval(18,-7,6,6,INK,LIGHT,1.5)
            d.oval(51,4,5,5,INK)
        if change:
            d.path(gilt,(-64,0),(-54,-39,52,-38,65,0),(23,-18,14,12,-64,0),line=LIGHT,w=2)


def legacy(s):
    d,u,p = s.d,s.u,s.move
    if s.action == 'nightVigil':
        with stage(s):
            with d.at(0,36,.93):
                bedside(d,s.t,u)
            for i in range(58):
                x,y=-157+(i%15)*22,-151+(i//15)*23
                if i<=u*58:
                    d.oval(x,y,6,6,LIGHT)
                    d.oval(x+3,y-2,5,5,'#363456')
    elif s.action == 'gatherKin':
        s.actor(1,.27+.09*p,.61,.56,pose='reach',walk=.37)
        s.actor(2,.85-.17*p,.59,.53,pose='heart',walk=.58)
        with stage(s):
            with d.at(0,48,.83):
                bedside(d,s.t,u)
    elif s.action == 'northSun':
        with stage(s):
            with d.at(-83+164*p,-53-81*p):
                d.oval(0,0,48,48,(1,.72,.12,.29))
                d.oval(0,0,38,38,LIGHT,GOLD,5)
                for i in range(16):
                    with d.at(r=i*pi/8+p):
                        d.path(GOLD,(-4,-43),(0,-66),(4,-43))
            bedside(d,s.t,u)
    elif s.action == 'lastWords':
        s.actor(1,.67,.57,.5,pose='pray',tilt=-.17*p,mood='grief')
        with stage(s):
            bedside(d,s.t,u,True)
            for i in range(17):
                with d.at(-119+10*sin(i+s.t)+i*6, -15-174*((p*.7+.37*i)%1)):
                    d.gem(0,0,.41,LIGHT)
    elif s.action == 'reviveBoy':
        s.actor(0,.32,size=.8,pose='reach')
        with stage(s):
            a = phase(u,.11,.64)
            orb(d,15+41*a,-83+151*a,1-.82*a,GOLD)
            cradle(d,54,74,.99,(s.t-1.7)*phase(u,.59,.91),'#42a6ae')
            flash(d,7,54,phase(u,.45,.96),radius=142)
    elif s.action == 'childAtGate':
        s.actor(0,.38+.09*p,size=.8,walk=.39,pose='guard')
        s.actor(1,.32+.39*p,size=.41,walk=.64,flip=False,mood='fear')
    elif s.action == 'unDraw':
        with stage(s):
            hands(d,90,11,-.02,True)
            with d.at(0,11+28*p,1,.95*phase(u,.39,1)):
                bow(d,0,0,-132+85*phase(u,.01,.62),True)
                arrow(d,-132+85*phase(u,.01,.62),0,154)
    elif s.action == 'nagaGem':
        s.actor(0,.25,.64,.61,pose='offer')
        with stage(s):
            with d.at(166,90,.68,-pi/2):
                warrior(d,'arjuna',0,0,1,False,s.t,u,'heart',feel='asleep')
            a = phase(u,.07,.66)
            orb(d,-64+93*a,-63+151*a,.64,'#10ab9f')
            flash(d,29,88,phase(u,.49,1),WAVE,radius=124)
    elif s.action in ('gildFur','trialRoll'):
        royal = s.action == 'trialRoll'
        if royal:
            s.actor(0,.67,.67,.64,pose='open')
        with stage(s):
            for i in range(57 if royal else 19):
                x=132*sin(i*17)
                d.oval(x,107+17*cos(i*13)+p*11*sin(i),8 if royal else 4,4,GOLD if royal else LIGHT,INK)
            mongoose(d,-68+143*p,62-44*sin(pi*p),2*pi*p,royal or p>.43)
            if not royal:
                flash(d,4,34,phase(u,.39,.86),radius=133)
    elif s.action == 'leadOut':
        for i,x in ((2,-118),(1,-15),(0,88)):
            s.actor(i,.5+(x+66*p-18)*s.k/s.w,size=.49,flip=False,walk=.57,
                    pose='reach' if i else 'open',mood='grief')
        with stage(s,1,.76):
            for i in (-1,1):
                x = i*(197-33*p)
                d.path(grad(x-29,0,x+29,0,INK,'#954523',INK),
                       (x-28,-434),(x+28,-434),(x+28,11),(x-28,11),line=GOLD,w=3)
                d.gem(x,-142,2)
    elif s.action == 'passStrength':
        s.actor(0,.24,size=.63,pose='heart',mood='asleep',tilt=-.22*p)
        s.actor(1,.76,size=.63,pose='open',tilt=.12*sin(p*pi))
        for i in range(19):
            a = phase(u,.012*i,.73+.012*i)
            x = (.24+.52*a)*s.w
            y = s.base-s.k*(147+sin(pi*a)*(42+51*sin(17*i)))
            with d.at(x,y,s.k):
                orb(d,0,0,.16+.04*cos(i),LIGHT)
    elif s.action == 'emerge':
        for i,x in enumerate((.23,.5,.77)):
            s.actor(i,x,.99-.39*phase(u,i*.11,.7+i*.11),.53,pose='open',walk=.4)
        with stage(s):
            surf(d,71,s.t)
    else:
        raise ValueError(s.action)


def sea(s):
    d,p,u = s.d,s.move,s.u
    if s.action == 'grindIron':
        with stage(s):
            d.oval(0,35,124,38,INK,STEEL,6)
            with d.at(41*sin(14*u),35+58*p,1,.23*sin(14*u)):
                d.stroke(INK,52,(0,-169),(0,-18))
                d.stroke(grad(-24,0,24,0,'#5a4151','#bbcece',INK),47,(0,-169),(0,-18))
            for i in range(37):
                a=(2*u+.37*i)%1
                d.oval(a*158*sin(31*i),38-111*sin(pi*a)+65*a,4,5,STEEL,INK)
            d.path(grad(-129,0,137,0,STEEL,INK,STEEL),(-126,32),(0,89,62,58,126,32),
                   (110,143,-110,143,-126,32),line=INK,w=3)
    elif s.action == 'lastShard':
        with stage(s):
            surf(d,103,s.t)
            hands(d,-157+75*p,16,-.21)
            with d.at(58-28*p,116-119*p,.88,-.68+.41*p):
                d.path('#489b97',(-60,0),(-109,-45),(-98,0),(-110,45),line=INK,w=2)
                d.path(grad(0,-51,0,51,'#1b5a68',WAVE,LIGHT),(-74,0),
                       (-32,-70,67,-62,103,0),(72,44,-18,67,-74,0),line=INK,w=3)
                d.oval(64,-12,9,9,LIGHT,INK,2)
                d.oval(66,-12,6,6,INK)
                for j in range(-2,3):
                    d.stroke('#377585',2,(1+j*15,-26),(25+j*15,2,22+j*15,4,j*15,25))
                a=phase(u,.44,.92)
                with d.at(5,28+35*a,1,a):
                    d.path(STEEL,(-19,0),(2,-15),(35,7),(-16,17),line=INK,w=2)
                    flash(d,3,1,a,radius=50)
    elif s.action == 'clubReeds':
        with stage(s):
            for x in (-122,-75,0,65,115):
                forge = phase(u,.25+abs(x)*.002,.7+abs(x)*.002)
                with d.at(x,164,1,(1-forge)*.22*sin(7*u+x)-x*.002*forge):
                    d.stroke('#71974a',8,(0,0),(0,-284))
                    d.path('#63b760',(0,-43),(8,-134,20,-149,40,-166),(0,-43))
                    d.stroke(grad(-16,0,16,0,INK,'#c0d3da',INK),7+19*forge,
                             (0,0),(0,-300*forge))
                    if forge:
                        d.oval(0,-288*forge,21*forge,35*forge,STEEL,INK,2)
            hands(d,-76,78,-.2)
    elif s.action == 'shesha':
        s.actor(0,.25,size=.62,pose='pray',mood='asleep',flip=False)
        with d.at(s.w*.25+21*s.k,s.base-184*s.k,s.k):
            pts = [(0,0)]+[(i*215*p/40, (75+31*sin(i*.21-9*u))*i*p/40) for i in range(1,41)]
            for col,width in ((INK,21),('#f6fcff',18),('#9fdae8',4)):
                d.stroke(col,width,*pts)
            with d.at(*pts[-1],.11+.89*p):
                d.path('#e2f4fa',(-9,11),(-79,-97,65,-125,20,-12),(5,15),line=GOLD,w=3)
                d.oval(12,-34,27,16,'#fffaf1',INK,2)
                d.oval(23,-38,5,6,INK)
                d.gem(2,-63,1.2)
    elif s.action == 'bindIron':
        with stage(s):
            d.stroke('#944e2c',16,(-350,0),(11,0))
            d.stroke(GOLD,3,(-350,-5),(11,-5))
            a = phase(u,.05,.57)
            with d.at(119-119*a,0,1,.24*(1-a)):
                d.path(grad(0,-41,0,41,STEEL,'#d9f1f1',INK),(-15,-46),
                       (106,0),(-15,46),(11,0),line=INK,w=3)
                d.stroke(INK,2,(0,0),(100,0))
            for i in range(7):
                if u>.53+i*.05:
                    d.stroke(GOLD,5,(-28+i*7,-12),(-20+i*7,12))
            hands(d,-108+49*p,46,-.25)
    else:
        raise ValueError(s.action)


def dog(d,x,y,t,moving=True):
    with d.at(x,y,.66):
        for side in (-1,1):
            for leg in (-1,1):
                a = side*leg*sin(t*9) if moving else 0
                knee = (leg*31+12*a+side*4,-31)
                foot = (leg*33+17*a+side*6,-5-10*max(0,a))
                d.stroke(INK,12,(leg*31,-58),knee,foot)
                d.stroke('#c78246',9,(leg*31,-58),knee,foot)
                d.oval(*foot,9,5,LIGHT)
        d.stroke('#b97642',12,(-33,-56),(-64,-83,-73,-100+13*sin(t*7),-44,-101))
        d.path(grad(0,-75,0,-36,'#994a2d','#de9749','#fff0b9'),(-38,-73),
               (26,-64),(46,-99),(57,-74),(41,-43),(11,-32,-5,-55,-30,-39),
               (-58,-37,-54,-72,-38,-73),line=INK,w=2)
        with d.at(48,-91,1,-.18+.15*cos(4*t)):
            d.path('#db9349',(-15,9),(-9,-33),(7,-17),(17,-17),(26,-6),(43,-2),
                   (31,13),(7,16),(-10,27),line=INK,w=2)
            d.oval(40,-2,5,4,INK)
            d.oval(16,-5,4,4,INK)
            d.stroke(INK,2,(29,7),(35,6))


def ascent(s):
    d,p,u = s.d,s.move,s.u
    if s.action == 'drownCity':
        with stage(s):
            palace(d,0,84,1,s.t)
            surf(d,107-231*p+9*sin(s.t*5),s.t)
    elif s.action == 'slackString':
        with stage(s):
            hands(d,86,24,0,True)
            # Only the bottom nock holds. The upper loop slips from his grip.
            for sign in (-1,1):
                with d.at(sy=sign):
                    for col,width in ((INK,10),(GOLD,7),(LIGHT,2)):
                        d.stroke(col,width,(0,0),(19,-56,-49,-71,-47,-112),(-43,-120,-39,-118,-37,-116))
            a=phase(u,.34,.75)
            x,y = -61+26*sin(7*u)-74*a,-95+162*a
            d.stroke(LIGHT,4,(-47,112),(-118,38,-39,30,x,y))
            hands(d,x-72,y,-.11)
    elif s.action == 'returnBow':
        with stage(s):
            with d.at(-11,-41+214*p,.97,-.31-1.24*p):
                for x in (31,73):
                    for i in range(4):
                        with d.at(x+6*i,43,.91,-pi/2+.03*i):
                            arrow(d,0,0,136)
                    d.path('#7e2d34',(x-7,-31),(x+27,-31),(x+21,76),(x-4,76),line=GOLD,w=3)
                bow(d,0,0,-47,True)
            surf(d,63,s.t)
            flash(d,1,66,phase(u,.21,.73),WAVE)
    elif s.action == 'follow':
        s.actor(0,.56+.25*p,size=.59,walk=.72,flip=False)
        with stage(s,1,.76):
            dog(d,-178+204*p,0,s.t)
    elif s.action == 'twinFalls':
        with stage(s,1,.74):
            for i,x in enumerate((-80,80)):
                a = phase(u,.03+.39*i,.55+.39*i)
                with d.at(x,-102+68*a,.57,(-1+2*i)*1.51*a):
                    warrior(d,s.cast[i],0,166,1,i==1,s.t,a,'open',feel='fear')
    elif s.action == 'footprints':
        with stage(s):
            for i in range(8):
                a=phase(u,i*.111,i*.111+.16)
                if not a:
                    continue
                with d.at(-82+12*(-1)**i+i*9,129-39*i,a,-.29,i%2==0):
                    d.oval(0,5,8,13,INK)
                    for j in range(5):
                        d.oval(j*4-7,-12+.22*j*j,2.8-.21*j,3,INK)
                with d.at(51+12*(-1)**i+6*i,141-39*i,a):
                    d.oval(0,0,7,5,INK)
                    for j in (-1,0,1):
                        d.oval(j*6,-8+abs(j)*3,2.7,4,INK)
    elif s.action == 'loyal':
        s.actor(0,.4,size=.84,pose='heart',tilt=.18*p,flip=False)
        with stage(s,1.3,.76):
            dog(d,53,0,s.t,False)
    elif s.action == 'companion':
        s.actor(0,.45+.32*p,size=.69,pose='rest',walk=.68,flip=False)
        with stage(s,1,.76):
            dog(d,-113+144*phase(u,.09,1),0,s.t)
    elif s.action == 'divineDog':
        s.actor(1,.21,size=.58,pose='pray')
        if u < .45:
            with stage(s,1,.76):
                dog(d,63,0,s.t,False)
        else:
            s.actor(0,.68,size=.74,pose='open',flip=True)
        with stage(s):
            orb(d,60,48-56*p,.05+2.11*sin(pi*u)**4,LIGHT)
            flash(d,64,51,phase(u,.21,.77),radius=160)
    elif s.action == 'breakNight':
        s.actor(1,.22,.67,.49,pose='open')
        s.actor(2,.78,.67,.54,pose='heart')
        with stage(s):
            for sign in (-1,1):
                with d.at(sign*(571*p-17),0,1,flip=sign<0):
                    d.path(INK,(0,-450),(768,-450),(768,450),(0,450),
                           (70,133,-90,-125,0,-450),line=GOLD,w=5)
        s.actor(0,.5,size=.65,pose='open')
    else:
        raise ValueError(s.action)


def sacrifice(s):
    d,u,p = s.d,s.u,s.move
    if s.action == 'drapeSnake':
        s.actor(1,.48,size=.71,pose='pray',mood='asleep')
        with d.at(s.w*.48,s.base-s.k*187,s.k):
            hands(d,-157+67*sin(pi*p),-94+109*p,.14)
            with d.at(0,-92+93*p):
                y=59+32*p
                pts=[(-57,y),(-25,27,-63,-16,-17,-9),(62,-13,21,4,62,y)]
                d.stroke(INK,19,*pts)
                d.stroke('#699250',15,*pts)
                d.stroke(GOLD,2,*pts)
                d.oval(62,y,12,7,'#608953',INK,2)
    elif s.action == 'splitFruit':
        with stage(s):
            for side in (-1,1):
                with d.at(side*64*p,15,1,side*.5*p,side<0):
                    d.path('#ffe197',(0,-77),(97,-96,97,97,0,83),line='#d04b20',w=10)
                    d.path('#619848',(0,-77),(5,-129,66,-117,74,-127),(58,-78),(0,-77))
                    for j in range(-3,4):
                        d.oval(14+23*cos(j*.47),j*15,3,4,'#b77c3d')
            d.stroke('#d86a47',12,(-27,8),(-9,23,-8,-63*p,24,-28*p+6*sin(12*u)))
            hands(d,-96,117,.14)
    elif s.action == 'wormStrike':
        s.actor(0,.27,size=.69,pose='open',mood='fear',tilt=-.3*phase(u,.75,1))
        with stage(s):
            hands(d,179,105,-.03,True)
            a = phase(u,.02,.7)
            b = phase(u,.66,.89)
            with d.at(73-58*b,67-67*a,.13+1.09*a,-.66*b):
                serpent(d,0,0,1,s.t)
            flash(d,-53,-48,phase(u,.73,1),GARNET)
    elif s.action == 'firePull':
        with stage(s):
            for i in range(7):
                a = phase(u,.08*i,.5+.08*i)
                with d.at((-1)**i*(210-207*a),-110+224*a*a,.49,7*a):
                    serpent(d,0,0,1,s.t)
            for i in range(-3,4):
                flame(d,i*25,131,1.42-.21*abs(i),s.t+i)
    elif s.action == 'freeSnakes':
        s.actor(0,.5,size=.64,pose='open')
        with stage(s):
            for side in (-1,1):
                serpent(d,side*(38+109*p),66-145*p,.75,s.t,side>0)
            for i in range(-2,3):
                flame(d,26*i,112,.01+1.1*(1-p),s.t+i)
    elif s.action == 'openBook':
        with stage(s):
            for i in (-2,-1,0,1,2):
                v = phase(u,(i+2)*.1,.59+(i+2)*.1)
                with d.at((1-v)*i*15,i*(7+34*v),1,.05*i*(1-v)):
                    d.path(grad(0,-17,0,17,'#f7db83','#c98435'),(-139,-16),(139,-16),
                           (139,16),(-139,16),line=INK,w=2)
                    for x in (-88,88):
                        d.oval(x,0,6,6,INK,LIGHT)
                    for j in range(-7,8):
                        d.stroke('#783921',1.7,(j*10-3,1),(j*10,11,j*10+9,-4,j*10-3,-5))
            hands(d,-225+85*p,97-26*p,-.39)
            hands(d,225-85*p,-119+27*p,.43,True)
    else:
        raise ValueError(s.action)


def play(s):
    if s.n <= 144:
        war(s)
    elif s.n <= 150 and s.action not in ('petalsAtBed','firstDuty'):
        reckoning(s)
    elif s.n <= 152:
        instruction(s)
    elif s.n <= 160:
        legacy(s)
    elif s.n <= 164:
        sea(s)
    elif s.n <= 170:
        ascent(s)
    else:
        sacrifice(s)
