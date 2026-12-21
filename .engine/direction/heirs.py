"""Gandhari, Kunti and Madri. The royal houses and the forest hermitage."""
from math import cos, pi, sin
from performers import INK, LIGHT, GOLD, GARNET, grad, gold
from props import cradle, lotus
from .exile import phase, stage, flare, EXTRA as EXILE_CAST

EXTRA = {
    'shurasena': ('king', '#326a90', 0, 'crown'),
    'kuntibhoja': ('king', '#883b29', 0, 'crown'),
    'vasudeva': ('nakula', '#367073', 0, 'wrap'),
    'vikarna': EXILE_CAST['vikarna'],
}

BLUE='#67cde1'
IVORY='#ffebc1'


def vessel(d,x,y,k,lid=0):
    with d.at(x,y,k):
        d.path(grad(-54,0,54,0,'#853122','#f69f51','#95381b'),
               (-29,-116),(-17,-85,-81,-79,-42,-14),(-29,0),(29,0),
               (42,-14),(81,-79,17,-85,29,-116),line=INK,w=3)
        d.stroke(GOLD,10,(-49,-46),(0,-35),(49,-46))
        d.oval(0,-112,34,10,'#672124',GOLD,3)
        with d.at(0,-113-lid*76,1,lid*.35):
            d.oval(0,0,38,11,gold(-37,37),INK,2)
            d.gem(0,-10,1.4)


def ripples(d,x,y,k,t):
    with d.at(x,y,k):
        for i in range(4):
            q=(t+i*.25)%1
            d.oval(0,0,69+78*q,11+14*q,None,(.69,.98,1.,.75*(1-q)),2.2)


def play(s):
    u,p,d,a=s.u,s.move,s.d,s.action
    if a=='footsteps':
        with stage(s,.55):
            for i in (0,1):
                q=phase(u,.42*i,.53+.45*i)
                x=-117+77*i+138*q
                with d.at(x,-63*sin(pi*q),1,-.29*sin(pi*q)):
                    d.stroke('#a75c39',38,(0,-228),(0,-14),(56,-6))
                    d.path('#42865e',(-46,-245),(39,-245),(32,-74),(-46,-72),line=GOLD,w=4)
                    d.stroke(GOLD,9,(-19,-47),(19,-47))
                    for j in range(5):
                        d.gem(-16+8*j,-39+2*sin(17*u+j),.59)
                v=phase(q,.78,1)
                if 0<v<1:
                    d.oval(x+21,10,73*v,13*v,None,(1,.89,.55,1-v),3)
    elif a=='blindfold':
        # Raise a flat band, fold both ends behind the head and tighten the knot.
        knot=phase(u,.5,1)
        s.actor(int(u>.51),.5,size=.91,pose='lift',v=.76+.21*sin(pi*p),flip=False)
        with d.at(s.cx,s.base,.91*s.k):
            y=-182-127*phase(u,0,.54)
            with d.at(6,y):
                wing=131-103*knot
                for sign in [-1,1]:
                    with d.at(0,0,1,flip=sign<0):
                        d.path('#3d1b44',(0,-11),(wing,-16),(wing+31*(1-knot),12+24*(1-knot)),
                               (0,11),line=GOLD,w=1.4)
                d.stroke('#42203e',17,(-20,0),(19,0))
                if knot:
                    d.path('#5a285b',(-30,0),(-29-49*knot,73*knot),(-48,85*knot),(-19,5),line=GOLD)
    elif a=='handover':
        s.actor(1,.16,size=.7,pose='offer',v=1-p)
        s.actor(2,.84,size=.74,pose='reach',v=p)
        s.actor(0,.29+.39*p,.73,.82,flip=False,walk=.73,pose='open')
        with stage(s,.73):
            for i in range(15):
                q=phase(u,i*.042,.37+i*.042)
                if 0<q<1:
                    d.oval((i-7)*13,5-22*sin(q*pi),3,5,GOLD)
    elif a=='window':
        with stage(s):
            d.path(grad(0,-172,0,99,'#323056','#f9814f',LIGHT),
                   (-125,109),(-125,-94),(0,-223),(125,-94),(125,109),line=GOLD,w=8)
            d.oval(0,70-115*p,33,33,LIGHT,GOLD,5)
            for i in range(-2,3):
                x=41*i
                d.stroke(INK,9,(x,-198+abs(x)),(x,109))
                d.path((1,.85,.38,.27),(x-4,111),(x+25,111),(x-65*p,203),(x-40-65*p,203))
            d.stroke(INK,22,(-139,106),(139,106))
    elif a=='invoke':
        with stage(s,.29):
            for i in range(18):
                with d.at(r=i*pi/9+.77*p):
                    d.path((1,.81,.24,.54),(0,28),(-18,63),(0,61+205*p),(18,63))
            d.oval(0,0,26+42*p,26+42*p,LIGHT,GOLD,4)
        s.actor(0,.5,size=.64,pose='pray',tilt=-.14*p)
    elif a=='earrings':
        with stage(s):
            cradle(d,0,22,1.18,s.t,GARNET)
            for sign in [-1,1]:
                with d.at(-58+34*sign,11,1,.25*sin(9*u)):
                    d.oval(0,0,8,11,None,GOLD,4)
                    d.gem(0,11,.75)
                    flare(d,5,5,.49*sin(pi*phase(u,.2+.14*sign,.74+.14*sign)))
            d.path(gold(-21,50),(-18,-8),(0,3),(23,-5),(60,9),(48,39),(-7,38),line=LIGHT,w=2)
    elif a=='seal':
        with stage(s):
            cradle(d,0,0,1.18,0,GARNET)
            d.stroke('#703319',8,(-113,55),(0,76),(111,52))
            x=-113+223*p
            y=55+19*sin(pi*p)
            d.stroke(GOLD,5,(-113,55),(-110+98*p,55+21*p),(x,y))
            d.stroke('#b86949',27,(x-40,195),(x+18,102),(x,y))
            d.stroke(GOLD,9,(x-6,114),(x+29,124))
            d.oval(x,y,8,11,IVORY)
    elif a=='launch':
        s.actor(0,.23,size=.74,pose='offer',tilt=.4*p)
        x=s.w*(.39+.21*p)
        y=s.h*(.51+.14*p)
        cradle(d,x,y,.62*s.k,s.t,GARNET)
        ripples(d,x,y+41*s.k,s.k*.72,u)
    elif a=='drift':
        s.actor(0,.14,.69,.57,pose='reach')
        x=(.38+.81*p)*s.w
        y=(.64-.23*p)*s.h
        k=s.k*(.61-.46*p)
        ripples(d,x,y+63*k,k,u*2)
        cradle(d,x,y,k,s.t,GARNET)
    elif a=='rescueBasket':
        s.actor(0,.69,size=.8,pose='lift',flip=True,tilt=-.49*(1-p),v=.49*p)
        x=s.w*(.33+.21*p)
        y=s.h*(.662-.28*p)
        ripples(d,s.w*.32,s.h*.71,s.k*.83,u)
        cradle(d,x,y,.65*s.k,s.t,GARNET)
        for i in range(13):
            q=phase(u,i*.037,.45+i*.037)
            if 0<q<1:
                d.oval(x+s.k*(i-6)*9,y+45*s.k+(s.h*.68-y)*q,3,7,BLUE)
    else:
        births(s)


def births(s):
    d,u,p,a=s.d,s.u,s.move,s.action
    if a=='dharma':
        # The petals close into a dharmachakra over Kunti's prayer.
        with stage(s,.26,.77):
            for i in range(8):
                with d.at(r=i*pi/4+.61*p):
                    y=-165+81*p
                    d.path('#a6482b',(-11,y),(0,y-34),(11,y),(0,0),line=GOLD,w=3)
            d.oval(0,0,82,82,None,GOLD,12)
            d.oval(0,0,18,18,LIGHT,GOLD,4)
            flare(d,0,0,.56*p)
        s.actor(0,.5,size=.55,pose='pray',v=p)
    elif a=='wind':
        s.actor(0,.5,size=.78,pose='lift')
        with stage(s):
            for i in range(25):
                q=(u+i*.04)%1
                angle=q*9+i
                x=161*cos(angle)
                y=149-262*q
                with d.at(x,y,1,angle):
                    d.path('#769348',(-14,0),(-6,-16,8,-6,14,0),(2,13,-8,11,-14,0),line=LIGHT)
                    d.stroke(LIGHT,1,(-14,0),(14,0))
            for i in range(3):
                y=66-59*i+19*sin(i+u*8)
                d.stroke((.71,.99,1.,.6),3,(-163,y-29),(21,y+39,176,y-38,133,y-56))
    elif a=='stone':
        with stage(s,.51):
            for sign in (-1,1):
                with d.at(sign*57*p,31*p,1,.17*sign*p,flip=sign<0):
                    d.path(grad(0,-12,0,104,'#928987','#45374a'),
                           (0,-11),(93,-9),(121,49),(107,98),(0,100),(13,64),(-9,40),line=INK,w=3)
            for i in range(15):
                q=phase(u,0,.93)
                d.oval(116*q*cos(i),76*q-103*sin(pi*q)*abs(sin(i)),5,7,'#827166')
            cradle(d,0,-66,.72,s.t,'#cb582c')
            flare(d,0,12,.51*sin(pi*phase(u,0,.56)))
    elif a=='jars':
        s.actor(0,.5,.5,.53,pose='open')
        with stage(s,.69):
            for i in range(100):
                row=i//10
                q=phase(u,.0066*i,.34+.0066*i)
                if q:
                    vessel(d,(i%10-4.5)*(24+row),-118+row*15,.208+row*.011,1-q)
    elif a=='twoCries':
        with stage(s):
            for sign,c in [(-1,'#b04630'),(1,'#542955')]:
                x=sign*88
                cradle(d,x,0,.67,s.t+sign*.35,c)
                for i in range(3):
                    q=phase(u,.08*i+.11*(1+sign),.59+.08*i+.11*(1+sign))
                    if 0<q<1:
                        with d.at(x,-40-84*q,q):
                            d.stroke((1,.94,.65,1-q),5,(-68,0),(-13,-51,13,-51,68,0))
    elif a=='flight':
        s.actor(0,.46,size=.51,pose='shield',tilt=-.2*p)
        with stage(s,.28):
            for i in range(13):
                q=phase(u,.036*i,.59+.034*i)
                x=(i-6)*18+(280*q if i%2 else -280*q)
                y=69-163*q+35*sin(i*12)
                with d.at(x,y,.57+.7*q):
                    amp=18*sin(s.t*8+i)
                    d.path(INK,(-33,amp),(-10,amp-6,0,-6,0,0),(0,-6,10,amp-6,33,amp),
                           (14,amp+3),(0,8),(-14,amp+3),line='#70648d',w=1.4)
    elif a=='holdClose':
        s.actor(0,.49,size=.96,pose='heart',flip=False,tilt=.16*p)
        with d.at(s.cx,s.base,s.k):
            cradle(d,97-56*p,-157-56*p,.58,s.t,'#542955')
            d.stroke('#af6942',22,(48,-222),(106,-117-56*p),(32,-142-51*p))
            d.stroke(GOLD,12,(51,-143-50*p),(52,-127-50*p))
    elif a=='extraJar':
        with stage(s,.62):
            for i in range(7):
                vessel(d,(i-3)*47,-69,.38)
            vessel(d,0,42,1.29,1-phase(u,.51,.95))
            for i in range(11):
                q=phase(u,.018*i,.39+.018*i)
                if 0<q<1:
                    d.oval(-107*(1-q),-210+98*q*q,5,8,LIGHT,GOLD)
            flare(d,0,-114,.66*sin(pi*phase(u,.64,1)))
    elif a=='thunder':
        s.actor(0,.33,size=.74,pose='pray')
        with stage(s):
            q=phase(u,.18,.63)
            points=[(115,-214),(50,-139),(81,-113),(29,-40),(54,-19),(-1,54)]
            for j in range(5):
                v=phase(q,.16*j,.16*j+.36)
                if v:
                    x,y=points[j]
                    x2,y2=points[j+1]
                    for col,w in [(BLUE,10),(LIGHT,4)]:
                        d.stroke(col,w,(x,y),(x+(x2-x)*v,y+(y2-y)*v))
            flare(d,0,54,sin(pi*phase(u,.5,.97)))
    elif a=='twins':
        s.actor(0,.5,.72,.79,pose='open')
        with stage(s,.65):
            for sign,cloth in [(-1,'#23857d'),(1,'#99436d')]:
                x=sign*(19+69*p)
                q=phase(u,.24,.84)
                lotus(d,x,12,.7-.29*q,p)
                if q:
                    cradle(d,x,-53*q,.64*q,s.t+.5*sign,cloth)
                flare(d,x,-62,.78*sin(pi*p))
    elif a=='family':
        s.actor(0,.23,.64,.63,pose='offer')
        s.actor(1,.74,.64,.64,pose='open')
        for i,name in enumerate(['yudhishthira','bhima','arjuna','nakula','sahadeva']):
            x=.17+i*.16
            q=phase(u,.067*i,.61+.067*i)
            s.actor(name,x+(.27 if i>2 else -.27)*(1-q),.73+.025*sin(i),.43-.02*i,
                    flip=i>2,walk=1-q,pose='heart',v=q)
    else:
        raise ValueError(a)
