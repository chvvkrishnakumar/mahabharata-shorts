"""The wager, the forest tales and Matsya. Coordinates are in stage units."""
from math import sin, cos, pi
from performers import INK, LIGHT, GOLD, GARNET, gold, grad, arrow
from props import chariot, horse

EXTRA = {
    'messenger': ('saha', '#825337', 14, 'wrap'),
    'vikarna': ('nakula', '#335476', 0, 'gem'),
    'princeuttara': ('nakula', '#e1743e', 0, 'gem'),
    'shalya': ('king', '#875045', 0, 'crown'),
    'kichaka': ('bhima', '#7f2132', 0, 'wrap'),
    'sudeshna': ('kunti', '#327565', 0, 'gem'),
    'brihannala': ('arjuna', '#9865a7', 0, 'wrap'),
    'rituparna': ('king', '#386887', 17, 'crown'),
    'hunter': ('bhima', '#623829', 16, 'wrap'),
    'shiva': ('bhima', '#579cb0', 16, 'sage'),
    'hanuman': ('bhima', '#ce572d', 14, 'crown'),
    'narada': ('king', '#de833a', 16, 'sage'),
    'blindking': ('king', '#856543', 17, 'closed'),
    'ashwapati': ('king', '#5c3276', 16, 'crown'),
    'indra': ('king', '#4d96ac', 17, 'crown'),
}
COPPER = '#b74b2b'
JADE = '#198c7a'
PEARL = '#fff6db'


def phase(u, start, end):
    p = min(1, max(0, (u-start)/(end-start)))
    return p*p*(3-2*p)


def stage(s, y=.43, size=1):
    return s.d.at(s.cx, y*s.h, s.k*size)


def flare(d, x, y, power):
    if power <= 0:
        return
    with d.at(x, y, power, power*.6):
        for i in range(10):
            with d.at(r=i*pi/5):
                d.path(LIGHT, (-4, 0), (0, -45 if i%2 else -70), (4, 0))
        d.oval(0, 0, 13, 13, PEARL)


def pot(d):
    d.path(gold(-90,90), (-68,0), (-127,82,-57,104,0,100),
           (57,104,127,82,68,0), line=INK,w=3)
    d.oval(0,0,78,25,'#6a261a',LIGHT,5)
    d.stroke(COPPER,15,(-86,42),(0,61),(86,42))
    for i in range(-4,5):
        d.gem(i*18,62-abs(i)*4,.9,JADE)


def wreath(d,x,y,k,fade=0):
    with d.at(x,y,k):
        d.stroke(JADE,7,(-50,0),(-36,133,36,133,50,0))
        for i in range(-9,10):
            xf=i*6-0.0056*i**3
            yf=96-i*i*1.15
            d.oval(xf,yf,8,9,'#b57b40' if i < fade*20-10 else PEARL,GOLD,1)
            if i%3 == 0:
                d.gem(xf,yf,1.1,GARNET)


def play(s):
    d, u, p, a = s.d, s.u, s.move, s.action
    if a == 'pearls':
        # The necklace slips off the gaming cloth, strand by strand.
        with stage(s):
            for i in range(27):
                q=phase(u,i*.016,.57+i*.016)
                angle=i*pi/26
                x=111*cos(angle)+23*sin(i)*q
                y=-100+sin(angle)*110+q*(245-105*sin(angle))-abs(sin(3*pi*q))*(1-q)*56
                d.oval(x,y,8,8,PEARL,GOLD,2)
                if i==13:
                    d.gem(x,y+19,2)
    elif a == 'drag':
        tug=phase(u,.14,.68)
        s.actor(1,.18+.39*phase(u,.24,.94),size=.77,flip=False,walk=tug,pose='guard',tilt=-.21*tug)
        s.actor(0,.43+.4*tug,size=.8,flip=True,pose='pull',walk=sin(pi*tug),v=tug)
    elif a == 'scales':
        s.actor(0,.22,size=.76,pose='point')
        with d.at(s.w*.63,s.h*.37,s.k*.78):
            d.stroke(INK,15,(0,159),(0,-94))
            d.stroke(GOLD,8,(0,159),(0,-94))
            theta=.36-.78*p+.14*sin(p*3*pi)
            with d.at(0,-66,1,theta):
                d.stroke(GOLD,9,(-106,0),(106,0))
                d.gem(0,0,2)
                for x in [-100,100]:
                    with d.at(x,0,1,-theta):
                        d.stroke(LIGHT,2,(-51,93),(0,0),(51,93))
                        d.path(gold(-52,52),(-56,93),(0,146,56,93,56,93),line=INK,w=2)
    elif a=='veil':
        # The boundless sari rises in folds around Draupadi, then hides the hall.
        s.actor(1,.81,size=.67,pose='guard',tilt=.12*p,mood='fear')
        s.actor(0,.42,size=.87,pose='pray')
        with d.at(s.w*.42,s.base,s.k):
            for i in range(7):
                q=phase(u,i*.062,.616+i*.062)
                crest=-31-191*q
                offset=37*sin(s.t*3+i)
                x=offset-141
                end=offset+145
                path=[(x,crest),(x+110,crest-85,end-96,crest+95,end,crest-40),
                      (end+95,crest-105,end+14,crest+77,end+23,crest+102)]
                for c,w in [(GOLD,49),(GARNET,44),('#db4b4b',26),(LIGHT,2)]:
                    d.stroke(c,w,*path)
                d.gem(offset,crest-2,.99,JADE)
    elif a=='infinite':
        tug=sin(4*pi*p)
        s.actor(0,.24,size=.76,pose='pray')
        s.actor(1,.76+.018*tug,size=.76,pose='pull',v=.5+.47*tug,tilt=.12*tug)
        with stage(s,.76):
            x=.26*s.w/s.k
            for i in range(1+int(p*6)):
                d.oval(27*sin(i*2),-9*i-9,100+11*cos(i),13,GARNET,GOLD,2)
            end=-54*p
            path=[(-x,-159),(-x/3,-136,x/3,-200,x,-153),
                  (x+38,-109,x/3,end-16,0,end)]
            for color,w in ((LIGHT,39),(GARNET,34),(COPPER,17),(GOLD,2)):
                d.stroke(color,w,*path)
            for i in range(10):
                v=(i/10+u*1.7)%1
                d.gem((2*v-1)*x,-159+7*sin(v*2*pi),.65,JADE)
    elif a == 'unlock':
        with stage(s):
            for sign in (-1,1):
                with d.at(sign*114*p,138*p*p,1,sign*p*.67,flip=sign<0):
                    for i in range(6):
                        d.oval(22+i*34,0,25,14 if i%2 else 5,None,INK,12)
                        d.oval(22+i*34,0,25,14 if i%2 else 5,None,GOLD,7)
            flare(d,0,0,sin(pi*phase(u,0,.56)))
    elif a == 'moons':
        s.actor(0,.28+.4*p,size=.47,walk=.9,flip=False)
        with stage(s,.34):
            for i in range(13):
                a0=(i-6)*.205
                rise=phase(u,i*.055,i*.055+.31)
                if rise:
                    with d.at(171*sin(a0),90-174*cos(a0),rise):
                        d.oval(0,0,13,13,LIGHT,GOLD,2)
                        if i<12:
                            d.oval(4,-3,10,10,'#403252')
    elif a == 'feast':
        with stage(s):
            pot(d)
            for i in range(113):
                x=68*sin(i*2.4)*(1-i/135)
                y=-7-i*.65+sin(i)*9
                q=phase(u,i*.005,i*.005+.4)
                if q:
                    with d.at(x,y*q,q,i):
                        d.oval(0,0,9,5,PEARL,GOLD)
            for i in range(5):
                d.stroke((1,.93,.77,.5),3,(i*21-45,-78*p),(30*sin(i+u*6),-115,i*19-75,-128,i*20-36,-150-24*sin(i+u*4)))
    elif a == 'swan':
        s.actor(0,.79,size=.77,pose='reach')
        with d.at((.08+.48*p)*s.w,(.22+.22*p)*s.h,.65*s.k):
            d.oval(-14,6,66,27,gold(-66,50),INK,2)
            d.stroke(GOLD,17,(23,9),(88,-4,5,-71,61,-71))
            d.oval(62,-71,18,13,LIGHT,GOLD,3)
            d.oval(69,-74,3,3,INK)
            d.path(COPPER,(77,-74),(103,-65),(77,-63))
            for i in range(7):
                with d.at(14,4,1,.5+.94*sin(u*5*pi)+.13*i):
                    d.oval(-57,0,65,11,LIGHT,GOLD,2)
    elif a=='copies':
        for i in range(5):
            s.actor(0,.5+(i-2)*.182*p,.71+.027*(i%2),size=.49,flip=False,walk=abs(i)*sin(p*pi)*.45)
    elif a=='wilt':
        s.actor(0,.5,size=1)
        with stage(s,.76):
            wreath(d,0,-274,.87,p)
            for i in range(7):
                q=phase(u,i*.09,i*.09+.44)
                if q:
                    with d.at((i-3)*12+17*sin(q*7),-204+193*q,.9,5*q):
                        d.oval(0,0,7,11,'#e99839',GARNET)
    elif a=='garland':
        s.actor(1,.61,size=.85)
        s.actor(0,.18+.17*p,size=.8,pose='lift',v=p)
        with d.at((.37+.24*phase(u,.08,.63))*s.w,.76*s.h,s.k):
            wreath(d,0,-183-167*sin(pi*p)-47*p,.78)
    elif a=='cut':
        with stage(s):
            for sign in (-1,1):
                with d.at(72*sign*phase(u,.57,1),0,1,flip=sign<0):
                    d.path('#bb344c',(0,-102),(146,-90),(136,97),(0,101),line=GOLD,w=3)
                    for j in range(4):
                        d.stroke(GOLD,3,(112+6*j,-86),(108+6*j,93))
            with d.at(0,-205+432*phase(u,0,.85)):
                d.path(PEARL,(0,69),(-9,-32),(9,-32),line=INK,w=2)
                d.stroke(GOLD,7,(-25,-32),(25,-32))
                d.stroke(INK,10,(0,-38),(0,-88))
    elif a=='team':
        k=s.k*(.63 if s.wide else .39)
        x=(.23+(.28 if s.wide else .2)*p)*s.w
        for j in (1,0):
            horse(d,x+(320+j*56)*k,s.base-19*j*k,k,s.t+.13*j)
            s.actor(j,(x-72*j*k)/s.w,.76-83*k/s.h,size=.62*k/s.k,pose='hold',flip=False)
        chariot(d,x,s.base,k,s.t)
    elif a=='restore':
        s.actor(int(p>.5),.5,pose='open',size=.9)
        with stage(s,.76):
            for i in range(15):
                q=phase(u,.01*i,.859+.01*i)
                x=99*sin(8*q+4*i)
                y=-410+460*q
                d.stroke(GOLD,9,(x-44,y-53),(-131,y+25,119,y-25,x+52,y+51))
                flare(d,x,y,.48*sin(pi*q))
    else:
        forest(s)


def forest(s):
    d,u,p,a=s.d,s.u,s.move,s.action
    if a=='boar':
        run=phase(u,0,.57)
        hit=phase(u,.56,.97)
        with stage(s,.47):
            with d.at(-124+118*run,38*hit,.87,.42*hit):
                for j in [-1,1]:
                    for sign in [-1,1]:
                        x=49*j
                        d.stroke(INK,16,(x,18),(x+10*sign,49),
                                 (x+sign*29*sin(14*run),82-hit*39))
                d.oval(0,0,82,51,grad(0,-55,0,57,INK,'#6d412b',INK),INK,3)
                d.path('#663527',(42,-28),(62,-66),(70,-41),(128,13),(117,31),(55,20),line=INK,w=3)
                d.path(PEARL,(88,16),(114,10,119,-6,124,-15),(123,29,103,24,88,16))
                d.oval(84,-11,6,4,LIGHT)
            for sign in (-1,1):
                with d.at(sign*(253*(1-phase(u,.26,.56))+26),-14+43*hit,1,.52,flip=sign>0):
                    arrow(d,-123,0,123)
            flare(d,20,0,sin(pi*phase(u,.54,.75)))
    elif a=='tail':
        effort=sin(pi*p)*(.86+.14*sin(26*u))
        # The old monkey watches without moving his tail.
        with d.at(.77*s.w,s.base,.75*s.k):
            d.oval(0,-57,47,57,'#926046',INK,2)
            d.oval(0,-58,34,48,'#e1c0a0')
            for sign in [-1,1]:
                d.oval(sign*34,-22,28,21,'#926046',INK,2)
                d.stroke('#bd8867',17,(34*sign,-82),(50*sign,-44),(11*sign,-29))
            with d.at(-12,-136,1,.13*sin(4*u)):
                for sign in [-1,1]:
                    d.oval(sign*36,0,18,18,'#ae7447',INK,2)
                    d.oval(sign*36,0,10,11,'#e8b884')
                d.oval(0,0,44,42,'#9c7251',INK,2)
                d.oval(-5,3,35,35,'#e9ba8f')
                for i in [-17,8]:
                    d.oval(i,-5,7,9,PEARL)
                    d.oval(i-3,-4,4,7,INK)
                d.oval(-8,16,28,17,'#dda47f')
                d.oval(-10,7,7,4,INK)
                d.stroke(INK,2,(-25,18),(-13,27,2,25,7,18))
        s.actor(0,.32,.81,size=.72,pose='pull',tilt=.85-.3*effort,v=effort)
        with stage(s,.74):
            x=.3*s.w/s.k
            for col,w in [(INK,23),('#b2703f',18),(GOLD,4)]:
                d.stroke(col,w,(x,-77),(x+35,-7,34,0,-9,-8),(-62,-17,-122,8,-142,-22))
            for i in range(3):
                d.oval(-16+i*12,-8,3,11,LIGHT)
    elif a=='leap':
        s.actor(0,.08+.83*p,.74-.29*sin(pi*p),.53,flip=False,pose='lift',tilt=.46)
        with d.at((.08+.83*p)*s.w,(.74-.29*sin(pi*p))*s.h,s.k):
            d.stroke('#c7773a',10,(-8,-80),(-85,-60,-110,-114,-178,-84+22*sin(p*6)))
    elif a=='giant':
        k=.42+.63*p
        with d.at(.61*s.w,s.base,s.k*k):
            d.stroke('#cc8033',21,(13,-132),(193,-30,184,-306,77,-253))
            d.oval(80,-253,16,16,GOLD)
        s.actor(0,.61,size=k,pose='open')
        s.actor(1,.22,size=.61-.26*p,pose='shield',tilt=-.17*p)
    elif a=='rescue':
        loose=phase(u,.46,.97)
        s.actor(0,.16,size=.62,pose='release')
        s.actor(1,.74-.13*loose,size=.75,pose='open',v=loose)
        with d.at((.74-.13*loose)*s.w,s.base,s.k):
            for i in range(4):
                d.oval(0,-154+i*9+131*loose,61+19*loose,11,None,COPPER,8)
                d.oval(0,-154+i*9+131*loose,61+19*loose,11,None,GOLD,3)
            arrow(d,-140+(phase(u,.21,.75)-.5)*s.w/s.k,-144,118)
            flare(d,-48,-144,sin(pi*phase(u,.36,.65)))
    elif a=='greens':
        s.actor(0,.68,size=.86,pose='reach',v=1-p)
        with d.at(.32*s.w,s.base-139*s.k,s.k*.68):
            pot(d)
        with d.at((.32+.3*p)*s.w,s.base-s.k*(139+125*p+36*sin(p*pi)),s.k*(1-.8*p),p*3):
            d.path(JADE,(-18,-2),(-5,-26,8,-4,24,0),(6,23,-14,12,-18,-2),line=LIGHT,w=2)
            d.stroke(LIGHT,2,(-11,0),(22,0))
    elif a=='guide':
        x=.14+.49*p
        s.actor(1,x,size=.69,pose='reach',flip=False,walk=.6)
        s.actor(0,x+.18,size=.77,pose='guard',flip=False,walk=.74)
        with d.at(x*s.w,s.base,s.k):
            d.stroke(INK,7,(56,-156),(66+21*sin(7*s.t),-9*abs(sin(7*s.t))))
            d.oval(56,-156,9,7,GOLD)
    elif a=='soul':
        s.actor(1,.41,.9,size=.57,tilt=1.49,mood='asleep')
        s.actor(2,.21,size=.59,pose='grief')
        s.actor(0,.74+.1*p,size=.87,pose='pull')
        with stage(s,.76):
            x=.25*s.w/s.k*p
            y=-69-132*p
            d.stroke(GOLD,3,(.25*s.w/s.k,-175),(84,-117,x+21,y-47,x,y))
            d.oval(x,y,24,30,None,LIGHT,2)
            flare(d,x,y,.54+.15*sin(11*u))
    elif a=='returnLife':
        rise=phase(u,.27,.95)
        s.actor(1,.69,size=.74,pose='offer',tilt=-.32*(1-rise))
        s.actor(0,.39,.91-.15*rise,size=.66,tilt=1.51-1.39*rise,
                mood='asleep' if rise<.18 else 'quiet',pose='heart')
        with stage(s,.76):
            q=phase(u,.02,.44)
            flare(d,-110+110*q,-283+212*q,1-q)
            for i in range(6):
                v=phase(u,.25+i*.045,.74+i*.045)
                flare(d,(i-3)*41,-70-181*v,.31*sin(pi*v))
    elif a=='exchange':
        with stage(s):
            with d.at(-99+198*p,-40*sin(pi*p),.77):
                d.path(gold(-80,80),(-79,-100),(-39,-114),(0,-21,39,-114,39,-114),
                       (79,-100),(52,76),(0,113),(-52,76),line=INK,w=4)
                d.oval(0,4,33,33,GARNET,LIGHT,4)
                flare(d,0,4,.41)
                for x in [-56,56]:
                    d.oval(x,121,16,24,None,GOLD,7)
                    d.gem(x,146,1.3)
            with d.at(113-223*p,35*sin(pi*p),1,.24-.48*p):
                d.stroke(INK,12,(0,-91),(0,159))
                d.stroke(GOLD,6,(0,-91),(0,159))
                d.path(LIGHT,(0,-161),(22,-76),(0,-92),(-22,-76),line=GOLD,w=3)
                d.gem(0,-91,1.3)
    elif a=='yoke':
        # The fleeing cart judders to a stop as Bhima seizes its pole.
        q=phase(u,0,.63)
        x=.08+.32*q
        k=.53*s.k
        s.actor(0,x,.76-82*k/s.h,size=.42,pose='guard')
        chariot(d,x*s.w,s.base,k,7*q)
        s.actor(1,x+130*s.k/s.w,size=.67,flip=True,pose='pull',tilt=-.19+.4*q)
    elif a=='gate':
        for i,name in enumerate(['yudhishthira',1,2,3]):
            s.actor(name,.11+i*.132+.25*p,.61+.052*i,size=.48,walk=1-p,flip=False,pose='guard')
        s.actor(0,.89-.13*p,size=.8,flip=True,pose='shield')
        with d.at(.71*s.w,s.base,s.k):
            for sign in [-1,1]:
                with d.at(0,-152,1,sign*p*.46):
                    d.stroke(INK,12,(0,-196),(0,146))
                    d.stroke(GOLD,6,(0,-196),(0,146))
                    d.path(LIGHT,(0,-227),(-12,-187),(12,-187))
    elif a=='drink':
        s.actor(0,.42,.79,size=.76,pose='reach',tilt=.16+.87*sin(pi*p))
        with stage(s,.735):
            d.oval(65,0,214,29,'#216e89')
            for i in range(4):
                q=phase(u,.26+i*.09,.62+i*.12)
                if 0<q<1:
                    d.oval(85,-5,136*q,23*q,None,(.85,1.,1.,1-q),3)
            for i in range(9):
                y=phase(u,.44,.89)
                d.oval(85+7*i-35*y,-7-103*sin(y*pi)+19*sin(i)*y,3,5,'#abeff7')
    else:
        matsya(s)


def matsya(s):
    d,u,p,a=s.d,s.u,s.move,s.action
    if a=='thought':
        s.actor(0,.21,size=.84,pose='heart')
        s.actor(1,.75,.56,.38+.18*p,pose='open')
        for i in range(24):
            q=phase(u,.021*i,.51+.021*i)
            flare(d,(.21+.54*q)*s.w,(.37-.17*sin(q*pi))*s.h,.18*s.k*sin(pi*q))
    elif a=='revive':
        for i in [1,2,0,3]:
            q=phase(u,.14*i,.55+.14*i)
            x=.155+.221*i
            y=.68+.027*i
            d.oval(x*s.w,y*s.h,71*s.k,9*s.k,None,(1.,.85,.3,1-q),4)
            s.actor(i,x,y+.091*(1-q),.49,pose='open',v=q,tilt=(1-q)*1.51*(-1 if i<2 else 1),
                    mood='asleep' if q<.48 else 'quiet')
    elif a=='hoist':
        with stage(s):
            d.path('#4a221d',(-195,220),(-162,-234),(-109,-227),(-120,-152),
                   (6,-112,49,-171,211,-119),(77,-142,-24,-55,-120,-110),(-131,243),line=INK,w=3)
            for i in range(12):
                with d.at(141+i*9,-128+19*sin(i),1,.74*i):
                    d.oval(0,0,15,29,JADE,INK,1)
            y=136-197*p
            d.stroke(GOLD,4,(-54,145),(-54,-125),(38,-132),(38,y))
            with d.at(38,y,1,.15*sin(10*p)):
                d.oval(0,0,85,24,'#933543',INK,2)
                for j in [-54,-47,47,54]:
                    d.stroke(GOLD,4,(j,-18),(j,18))
        s.actor(0,.26,.76-.36*p,.49,pose='pull',walk=.8)
    elif a=='cook':
        s.actor(0,.36,size=.92,pose='hold')
        with stage(s,.58,.86):
            pot(d)
            q=11*u
            x=49*sin(q)
            d.stroke(INK,11,(x,9*cos(q)),(-58+32*sin(q),-134))
            d.stroke(GOLD,6,(x,9*cos(q)),(-58+32*sin(q),-134))
            for i in range(9):
                v=(u*1.85+i*.235)%1
                d.oval(52*sin(i+q/4),-108*v,9,6,'#94ae4d' if i%2 else '#ef933f')
    elif a=='dance':
        for i in (0,1):
            t=2*pi*u-.54*i
            s.actor(i,.31+i*.39+.073*sin(t),.74-.046*abs(sin(2*t)),.72-i*.13,
                    pose='lift',walk=.58,v=.5+.5*sin(t),tilt=.12*sin(t))
    elif a=='wrestle':
        grab=phase(u,0,.25)
        toss=phase(u,.29,.95)
        s.actor(0,.25+.18*grab,size=.78,pose='pull',tilt=.48*grab-.64*toss)
        s.actor(1,.72-.12*grab-.17*toss,.76-.28*sin(pi*toss)+.14*toss,.69,
                pose='guard',tilt=-1.53*toss,flip=True)
    elif a=='jump':
        q=phase(u,0,.47)
        run=phase(u,.28,.89)
        chariot(d,.15*s.w,s.base,s.k*.59,0)
        s.actor(0,.15+.33*q+.29*run,.68+.08*q-.16*sin(pi*q),.62,flip=False,walk=1,pose='open')
        s.actor(1,.14+.48*phase(u,.24,1),.75,.68,pose='reach',walk=.9,flip=False)
    elif a=='string':
        # The string snaps through neutral and rings in progressively smaller arcs.
        release=phase(u,.33,.44)
        amp=1-release
        with stage(s):
            for c,w in [(INK,19),(GOLD,12),(GARNET,4)]:
                d.stroke(c,w,(-19,-177),(107,-80,107,80,-19,177))
            x=-19-118*amp+42*release*sin(62*u)*(1-p)
            d.stroke(LIGHT,3,(-19,-177),(x,0),(-19,177))
            for i in range(4):
                q=phase(u,.36+i*.085,.74+i*.085)
                if 0<q<1:
                    d.oval(-19,0,190*q,209*q,None,(1.,1.,.79,1-q),5)
    elif a=='steps':
        # Close-up of alternating ankles with ghungroo, heel strike then toe.
        with stage(s,.56):
            for i in [0,1]:
                q=phase(u,i*.43,.55+i*.42)
                with d.at(-95+81*i+97*q,-77*sin(q*pi),1,-.38*sin(q*pi)):
                    d.stroke('#b26645',33,(0,-258),(0,-7),(50,-2))
                    d.path('#8f315c',(-48,-268),(39,-268),(32,-81),(-52,-86),line=GOLD,w=4)
                    for j in range(-2,3):
                        d.oval(j*10,-41+4*cos(u*29+j),6,8,GOLD,INK,2)
                    flare(d,53,10,.45*sin(pi*phase(q,.79,1)))
    elif a=='curtain':
        s.actor(0,.5,.72+.04*p,.49+.4*p,walk=.85,pose='open')
        with stage(s):
            for sign in [-1,1]:
                with d.at(183*sign*p,0,1,flip=sign<0):
                    for i in range(11):
                        x=i*37
                        d.path(grad(x,0,x+40,0,INK,GARNET,'#690b26'),(x-4,-380),(x+39,-380),
                               (x+39,211),(x+16,221),(x-4,211),line=GOLD,w=1)
    elif a=='awake':
        s.actor(2,.17,size=.6,pose='guard')
        s.actor(1,.83,size=.69,pose='pray')
        with stage(s,.65):
            d.stroke(INK,42,(-139,0),(125,0))
            d.stroke(GARNET,28,(-139,0),(125,0))
            d.stroke(GOLD,8,(-139,18),(125,18))
        s.actor(0,.48,.72-.09*p,.54,flip=False,pose='reach',tilt=-1.51*(1-p),
                mood='asleep' if p<.16 else 'quiet')
    elif a=='villages':
        with stage(s):
            for i,(x,y) in enumerate([(-99,-63),(62,-76),(3,16),(-102,116),(112,106)]):
                q=phase(u,.149*i,.399+.149*i)
                if q:
                    with d.at(x,y,q):
                        d.path('#f5b65d',(-41,0),(-41,-50),(41,-50),(41,0),line=INK,w=2)
                        d.path(COPPER,(-56,-44),(0,-89),(56,-44),line=GOLD,w=3)
                        d.path(INK,(-9,0),(-9,-31),(10,-31),(10,0))
                        for j in range(3):
                            z=(u*2+.32*j)%1
                            d.oval(27+8*sin(6*z),-61-47*z,6,9,(1,1,1,.6*(1-z)))
    elif a=='meal':
        s.actor(1,.71,size=.71,pose='offer',v=1-p)
        s.actor(0,.29,size=.71,pose='reach',v=p)
        with d.at((.61-.23*p)*s.w,s.base-s.k*(131+15*sin(pi*p)),.81*s.k):
            d.oval(0,0,80,17,JADE,LIGHT,2)
            d.oval(0,-8,30,14,PEARL)
            for j in [-47,47]:
                d.oval(j,-6,12,8,'#e78b33')
            for i in range(3):
                x=(i-1)*15
                d.stroke((1,1,1,.54),3,(x,-27),(x-17,-44,x+19,-58,x+14*sin(6*u+i),-79))
    else:
        raise ValueError(a)
