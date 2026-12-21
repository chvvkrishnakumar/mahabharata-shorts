"""From the arena to Panchala. The fire motif changes from threat to sacrifice."""
from math import sin, cos, pi
from performers import INK, GOLD, LIGHT, GARNET, grad, gold, arrow, diadem
from props import chariot, wheel
from .exile import phase, stage, flare, PEARL, EXTRA as EXILE_CAST

EXTRA = {
    'purochana': ('king', '#813952', 0, 'wrap'),
    'miner': ('bhima', '#887743', 0, 'wrap'),
    'hidimbi': ('madri', '#447443', 0, 'hair'),
    'hidimba': ('bhima', '#392642', 0, 'wing'),
    'baka': ('bhima', '#693752', 0, 'gem'),
    'ghatotkacha': ('bhima', '#4e3257', 0, 'wing'),
    'dhrishtadyumna': ('arjuna', '#b65834', 0, 'crown'),
    'shiva': EXILE_CAST['shiva'],    'messenger': EXILE_CAST['messenger'],
}


def flame(d,x,y,k,t):
    if k<=0:
        return
    with d.at(x,y,k):
        for w,c in [(1,'#d43521'),(.78,'#ff811a'),(.47,LIGHT)]:
            with d.at(s=w):
                dx=27*sin(t)
                d.path(c,(-17,0),(-49,-51,17,-73,dx,-145-22*cos(t)),
                       (49,-63,31,-13,17,0),(7,9,-9,9,-17,0))


def cart(s,x,food):
    d=s.d
    with d.at(x*s.w,s.base,.72*s.k):
        d.stroke(INK,17,(-122,-87),(167,-87))
        d.stroke(GOLD,7,(-122,-87),(167,-87))
        for i in range(food):
            a=(i%5-2)*37
            y=-123-33*(i//5)
            d.oval(a,y,21,26,'#f8ce78',INK,2)
            d.stroke(GARNET,4,(a-8,y-18),(a+8,y-18))
        d.path('#7b292c',(-118,-93),(-129,-129),(115,-129),(106,-93),line=GOLD,w=3)
        for sign in [-1,1]:
            wheel(d,sign*71,-53,.65,-11*x)


def play(s):
    u,p,d,a=s.u,s.move,s.d,s.action
    if a=='drops':
        with stage(s):
            with d.at(0,78,3.1):
                diadem(d,'sun',GARNET)
            for i in range(9):
                q=phase(u,.069*i,.44+.069*i)
                if 0<q<1:
                    with d.at((i-4)*21,-84+247*q*q):
                        d.path('#80cbec',(0,-13),(-25,16,23,16,0,-13),line=LIGHT,w=2)
                        d.oval(2,1,1.4,3,'#ffffff')
    elif a=='descend':
        s.actor(1,.82,size=.68,pose='open')
        for i in range(4):
            x=.2+.096*i
            y=.76-.041*(4-i)
            d.stroke(INK,16,(0,y*s.h),(x*s.w,y*s.h))
            d.stroke(GOLD,8,(0,y*s.h),(x*s.w,y*s.h))
        q=sum(phase(u,.18*i,.18*i+.18) for i in range(4))
        s.actor(0,.16+.46*p,.596+.041*q,size=.74,flip=False,walk=.8,tilt=.18*p)
    elif a=='board':
        k=.67*s.k
        q=phase(u,.07,.73)
        x=.59+.07*p
        s.actor(1,x+65*k/s.w,.76-84*k/s.h,.52,flip=True,pose='shield',tilt=.27*q)
        s.actor(0,.09+(x-.09-55*k/s.w)*q,.76-(84*k/s.h)*q-.25*sin(pi*q),
                .58,flip=False,pose='guard',walk=1-q,tilt=.22*sin(pi*q))
        chariot(d,s.w*x,s.base,k,s.t)
    elif a=='divide':
        with stage(s):
            for sign in (-1,1):
                with d.at(43*p*sign,0,1,flip=sign<0):
                    d.path('#d7b463',(0,-114),(88,-122),(130,-53),(99,19),(126,85),(0,108),
                           line=INK,w=3)
                    d.stroke('#458695',9,(22,-109),(87,-16,0,-17,68,95))
                    for j in [26,78,106]:
                        d.oval(j,41,7,7,GARNET,LIGHT,2)
                    with d.at(63,-65*phase(u,.33,.92),.83):
                        diadem(d,'crown',GARNET)
    elif a=='doors':
        s.actor(0,.5,size=.83,pose='heart',mood='fear')
        for side in (-1,1):
            with d.at(s.cx+side*(.46-.46*p)*s.w,0,s.k,flip=side<0):
                width=.5*s.w/s.k
                height=.76*s.h/s.k
                d.path(grad(0,0,width,0,'#441426','#873325',INK),
                       (0,0),(width,0),(width,height),(0,height),line=GOLD,w=4)
                for j in range(6):
                    d.gem(21,49+j*58,1.3)
                d.oval(57,217,24,24,None,GOLD,6)
    elif a=='resin':
        s.actor(0,.3,size=.7,pose='offer')
        with stage(s,.59):
            d.stroke('#452021',37,(-136,67),(147,67))
            d.oval(27,49,14+109*p,8+8*p,'#df7527',LIGHT,2)
            with d.at(8,-49,1,.11+2.18*sin(pi*p)):
                d.oval(0,0,46,58,'#ad4823',INK,3)
                d.stroke(GOLD,13,(-21,-55),(21,-55))
            if .25<p<.75:
                d.stroke('#ff9e28',9,(48,-31),(59,19),(45,49))
    elif a=='mouse':
        with stage(s):
            d.stroke('#734733',79,(-225,61),(226,61))
            d.stroke(INK,57,(-85,5),(-32,84),(172,84))
            for i in range(7):
                flame(d,46*i-154,11,phase(u,.09*i,.32+.09*i),s.t*5+i)
            q=phase(u,.1,.62)
            x=-143+113*q+158*phase(u,.61,1)
            y=-4+92*phase(u,.32,.65)
            with d.at(x,y,.81,.86*sin(pi*q)):
                d.stroke('#fcaf93',4,(-18,1),(-61,17,-74,-33,-87,-8))
                d.oval(0,0,32,20,'#d2a491',INK,2)
                d.oval(27,2,16,13,'#ebc69c')
                d.oval(18,-12,9,9,'#e69f8f',INK,2)
                d.oval(32,0,3,3,INK)
    elif a=='dig':
        s.actor(0,.28,size=.78,pose='push',v=p)
        with stage(s,.63):
            q=phase(u,.02,.46)
            with d.at(-84,-83,1,-.43+2.81*q):
                d.stroke('#864131',15,(0,31),(0,-154))
                d.path('#a5b5c3',(-83,-123),(-63,-193,71,-193,83,-123),
                       (49,-152,-41,-152,-83,-123),line=INK,w=3)
            hit=phase(u,.4,1)
            for i in range(21):
                d.oval(14+130*hit*cos(i),54-91*sin(hit*pi)*(1+sin(i)*.6),
                       8,6,'#965329',INK,1)
    elif a=='ignite':
        s.actor(0,.21,size=.77,pose='reach',tilt=.27*sin(pi*p))
        with stage(s,.72):
            d.stroke('#4a211d',21,(-72,-168),(0,-41))
            flame(d,0,-42,.56,s.t*5)
            for i in range(11):
                flame(d,i*29-95,0,(1+.33*sin(i))*phase(u,i*.043,.57+i*.043),s.t*7+i)
    elif a=='tunnel':
        with stage(s):
            d.stroke('#3b2118',48,(-232,100),(-151,-233,96,-232,244,99))
            d.stroke('#6d402a',17,(-232,100),(-151,-233,96,-232,244,99))
        for i,name in enumerate([0,1,2,3,'nakula','sahadeva']):
            x=.29+.61*p-i*.135
            s.actor(name,x,.72+.039*cos(pi*x),.42,flip=False,pose='guard',tilt=.36,walk=1)
    elif a=='slam':
        q=phase(u,.13,.92)
        s.actor(0,.24+.24*q,size=.72,pose='push',tilt=.52*q)
        s.actor(1,.64+.03*q,.74-.18*sin(pi*q)+.18*q,.79,pose='guard',tilt=1.56*q)
        for i in range(11):
            z=phase(u,.71,1)
            if z:
                d.oval(s.w*(.64+z*.28*cos(i)),s.h*(.74-.073*z*abs(sin(i))),27*z,15*z,(.94,.72,.47,1-z))
    elif a=='grow':
        s.actor(1,.16,size=.6,pose='reach')
        s.actor(2,.84,size=.67,pose='open')
        s.actor(0,.5,.73-.08*phase(u,.76,1),.27+.61*phase(u,.02,.8),pose='pray',tilt=.22*phase(u,.75,1))
    elif a=='appear':
        s.actor(0,.5,.06+.7*phase(u,0,.56),.96,pose='strike',tilt=.19*(1-p))
        with stage(s,.75):
            for i in range(6):
                q=phase(u,.48+.043*i,.78+.044*i)
                if 0<q<1:
                    d.oval(0,0,211*q,34*q,None,(1,.84,.29,1-q),6)
    elif a=='cart':
        s.actor(0,.81,size=.92,pose='point')
        cart(s,.13+.32*p,15)
    elif a=='devour':
        s.actor(0,.66,size=.85,pose='reach',v=.5+.5*sin(10*pi*u))
        cart(s,.29,int((1-p)*15))
        q=u*5%1
        with d.at((.31+.28*q)*s.w,s.base-s.k*(121+135*q+48*sin(q*pi)),s.k):
            d.oval(0,0,17,11,LIGHT,GOLD,2)
    else:
        panchala(s)


def panchala(s):
    d,u,p,a=s.d,s.u,s.move,s.action
    if a in ('flameBorn','fireBloom'):
        warrior=a=='flameBorn'
        with stage(s,.73):
            for i in range(-4,5):
                flame(d,i*28,0,1.23+.6*cos(i)+.23*sin(5*s.t+i),s.t*6+i)
        if warrior:
            s.actor(0,.5,.76+.31*(1-p),.78,pose='drawSword',v=p,walk=.57)
        else:
            s.actor(0,.5,.73+.17*(1-p),.69+.13*p,pose='open',v=p)
        with stage(s,.76):
            for i in range(-5,6):
                shift=0 if warrior else p*(67 if i>=0 else -67)
                flame(d,i*23+shift,0,(1.61 if warrior else 1.09)*(1-p)+.35,s.t*9+i)
                if not warrior:
                    with d.at(i*31+27*sin(i+u*6),-319*p+25*sin(i),1,7*p+i):
                        d.oval(0,0,6,13,'#ff898d',LIGHT,1)
            d.stroke('#712e27',29,(-134,-11),(134,-11))
            d.stroke(GOLD,5,(-134,-22),(134,-22))
    elif a=='aperture':
        with stage(s):
            for i in range(4):
                radius=69-i*15
                d.oval(0,-75,radius,radius,GARNET if i%2 else LIGHT,INK,2)
            wheel(d,0,0,1.72,-5.4*p)
            with d.at(0,10,.91,-pi/2):
                arrow(d,-113,0,98)
    elif a=='fiveShots':
        with stage(s):
            fall=phase(u,.79,1)
            with d.at(0,-116+263*fall,1,fall*2.8):
                for i in range(4):
                    radius=48-i*10
                    d.oval(0,0,radius,radius,GARNET if i%2 else PEARL,INK,2)
                for j in range(5):
                    q=phase(u,.15*j,.19+.15*j)
                    if q>0:
                        with d.at(5*(j-2),339*(1-q),1,-pi/2+.048*(j-2)):
                            arrow(d,-85,0,85)
                    flare(d,0,0,.41*sin(pi*phase(u,.15*j+.15,.15*j+.26)))
            # Side view of the rotating mechanism. The slots clear the arrow path.
            with d.at(0,21):
                d.oval(0,0,157,14,None,GOLD,7)
                for j in range(6):
                    angle=(j+0.5)*pi/3+(u-.125)*pi/.45
                    x=145*sin(angle)
                    y=14*cos(angle)
                    d.oval(x,y,14,14,'#8b361e',LIGHT,3)
    elif a=='potter':
        s.actor(0,.28,size=.69,pose='hold')
        with d.at(.65*s.w,s.base,s.k*.81):
            d.oval(0,-26,109,23,'#683724',GOLD,5)
            for i in range(12):
                t=s.t*4+i*pi/6
                d.oval(98*cos(t),-25+19*sin(t),6,4,LIGHT)
            with d.at(0,-41,1,sy=.53+.47*p):
                d.path(grad(-60,0,60,0,'#772b16','#f4834a','#64301a'),
                       (-41,0),(-135,-131,-5,-85,-44,-174),(44,-174),
                       (5,-85,135,-131,41,0),line=INK,w=3)
                d.oval(0,-174,45,11,'#4e2419','#f98d58',4)
                for i in range(9):
                    t=5*s.t+i*2*pi/9
                    if sin(t)>0:
                        d.gem(cos(t)*65,-55+sin(t)*9)
    elif a=='fiveLamps':
        s.actor(0,.5,.68,.71,pose='pray')
        with stage(s,.73):
            for i in range(5):
                x=(i-2)*66
                y=-7*(i-2)**2
                q=phase(u,.156*i,.35+.156*i)
                d.path(gold(x-31,x+31),(x-31,y),(x-17,y+36,x+19,y+36,x+31,y),line=INK,w=2)
                flame(d,x,y,q*.34,s.t*5+i)
                flare(d,x,y-26,.28*sin(pi*q))
    else:
        raise ValueError(a)
