"""The founding of Indraprastha, Arjuna's travels and the invitation."""
from math import sin, cos, pi
from performers import INK, LIGHT, GOLD, GARNET, gold, grad, arrow, bow, diadem
from props import horse, chariot, cradle
from .aftermath import phase, stage, hands, surf, flash, palace, WAVE

EXTRA = {
    'herdsman': ('king','#ad8444',0,'wrap'),
    'manipuri': ('madri','#138d9d',0,'hair'),  # Princess Chitrangada of Manipur
    'chitravahana': ('king','#195b91',0,'crown'),
    'drummer': ('nakula','#843575',0,'wrap'),
    'balarama': ('bhima','#3649a5',0,'wrap'),
    'agni': ('king','#d73618',0,'sage'),
    'indra': ('king','#4d96ac',17,'crown'),
    'varuna': ('king','#1d897f',0,'crown'),
    'maya': ('king','#6b4a73',0,'wrap'),
    'jarasandha': ('bhima','#8b2c32',0,'crown'),
    'captive': ('king','#782463',0,'crown'),
    'prisoner': ('king','#1f7953',0,'crown'),
    'brihadratha': ('king','#a3582f',0,'crown'),
    'queenwest': ('kunti','#6d307e',0,'gem'),
    'queeneast': ('madri','#167785',0,'hair'),
    'jaradevi': ('madri','#926731',0,'hair'),
    'srutashrava': ('kunti','#539931',0,'hair'),
    'shishupala': ('bhima','#873775',0,'crown'),
}


def cattle(d,x,y,t,size):
    with d.at(x,y,size):
        for i in (-1,1):
            for j in (-1,1):
                a = sin(t*8)*i*j
                leg = (i*47+j*6+22*a,-7-14*max(0,j*i*cos(8*t)))
                d.stroke(INK,14,(i*42,-82),leg)
                d.stroke('#debb88',11,(i*42,-82),leg)
                d.oval(*leg,9,6,INK)
        d.stroke(INK,5,(-56,-97),(-77,-90,-61,-47,-83+sin(t*7)*15,-34))
        d.oval(0,-84,66,36,'#fff0b9',INK,2)
        d.oval(-19,-88,22,18,'#9a5431')
        with d.at(61,-101+sin(t*8)*6):
            for i in (-1,1):
                d.path('#ffe7bf',(i*9,-7),(i*26,-18),(i*33,-48),(i*27,-12),(i*21,0),line=INK,w=2)
            d.oval(4,1,23,30,'#f0b976',INK,2)
            d.oval(14,22,19,11,'#bf6b4a',INK,2)
            d.oval(9,-3,4,4,INK)
            d.oval(21,21,3,2,INK)
            d.stroke(GARNET,4,(-28,11),(-11,41))
            d.gem(-11,45,.9,GOLD)


def play(s):
    d,u,p = s.d,s.u,s.move
    if s.action == 'raiseCity':
        with stage(s):
            palace(d,0,218-217*phase(u,.03,.77),1.02,s.t)
            d.path('#356356',(-224,0),(224,0),(297,178),(-278,178))
            d.path('#dec687',(-8,0),(11,0),(67*p,165),(-65*p,165))
            for x in (-1,1):
                for j in range(3):
                    a = phase(u,.13*j,.52+.16*j)
                    with d.at(x*(64+36*j),22+51*j,.02+a*.47):
                        d.stroke('#773721',17,(0,0),(0,-77))
                        d.oval(0,-80,47,59,'#279460',GOLD,3)
                        for b in (-28,0,28):
                            d.oval(b,-82+19*cos(b),6,7,'#e57f24')
    elif s.action == 'openDoor':
        with stage(s):
            d.path('#23162c',(-154,-182),(154,-182),(154,163),(-154,163))
            bow(d,38,0,-9,True)
            for side in (-1,1):
                with d.at(side*139*p,0,1,flip=side<0):
                    d.path(grad(0,0,156,0,'#4b1833','#b65631','#421c31'),
                           (0,-182),(156,-182),(156,163),(0,163),line=GOLD,w=5)
                    for y in (-133,114):
                        for x in range(18,148,26):
                            d.gem(x,y,1,GOLD)
                    d.oval(28,10,13,19,None,GOLD,5)
            hands(d,-82-136*p,27,-.15)
    elif s.action == 'driveCattle':
        s.actor(0,.21+.31*p,size=.64,walk=.69,pose='point',flip=False)
        with stage(s,1,.76):
            cattle(d,-47+211*p,-52,s.t,.58)
            cattle(d,-77+161*p,1,s.t+.39,.84)
    elif s.action == 'underCurrent':
        s.actor(1,.76-.19*p,.97,.61,flip=True,pose='pull',tilt=-.16)
        s.actor(0,.25+.13*p,.63+.32*p,.62,flip=False,pose='reach',tilt=.6*p)
        with stage(s):
            surf(d,13-37*p,s.t)
            for i in range(27):
                y=(i*23-151*u)%157
                d.oval(91*sin(i*73)+9*cos(s.t+i),y-19,3+i%5,4+i%5,None,WAVE,1.5)
    elif s.action == 'smallHeir':
        with stage(s):
            cradle(d,0,61,1.14,s.t,'#199ab2')
            with d.at(-46,28-94*(1-p),.75,.22):
                diadem(d,'crown',GOLD)
                flash(d,0,-48,phase(u,.49,.98))
    elif s.action == 'festival':
        s.actor(0,.5,size=.91,pose='open')
        with stage(s):
            d.path(grad(0,-11,0,115,'#eaac37','#893421',INK),(-103,0),
                   (-85,131,65,144,103,0),line=GOLD,w=4)
            for x in range(-85,95,34):
                d.stroke(LIGHT,3,(x,0),(x*.46,86),(x+14,0))
            d.oval(0,0,104,33,'#f6cf84',INK,4)
            d.oval(0,0,42,17,'#8c5135')
            for side in (-1,1):
                a=abs(sin(u*11+side*pi/4))
                d.stroke(INK,11,(side*123,-78),(side*33,-96*a))
                d.stroke(GOLD,7,(side*123,-78),(side*33,-96*a))
                if a<.29:
                    flash(d,side*33,-5,a/.29,radius=33)
    elif s.action == 'elope':
        x = .19+.35*p
        s.actor(0,x+.04,.66,.48,flip=False,pose='hold')
        s.actor(1,x-.04,.66,.47,flip=False,pose='heart')
        with d.at(s.w*x,s.base,s.k*.58):
            chariot(d,0,0,1,s.t)
            horse(d,218,1,1,s.t)
    elif s.action == 'arrowRoof':
        s.actor(0,.42,size=.61,pose='aim',mood='focus')
        with stage(s):
            for j in range(13):
                x=-155+25*j
                a=phase(u,.019*j,.51+.025*j)
                with d.at(x,-139+311*(1-a),1,-.12*x/155):
                    arrow(d,-56,0,108)
                for i in range(5):
                    y=-268+((i*78+u*513+j*17)%380)
                    if y < -146 or a<.91:
                        d.stroke(WAVE,2.4,(x,y),(x-5,y+17))
                flash(d,x,-139,phase(u,.48+j*.025,.66+j*.025),WAVE,radius=29)
    elif s.action == 'freeKings':
        for i in range(2):
            s.actor(i,.34+.32*i,size=.55+.14*phase(u,.61,1),walk=.42,pose='open')
        with stage(s):
            with d.at(0,-347*phase(u,.16,.93)):
                for x in range(-160,162,40):
                    d.stroke(INK,18,(x,-178),(x,163))
                    d.stroke('#637484',4,(x-3,-178),(x-3,163))
                d.stroke(INK,23,(-173,15),(173,15))
                d.gem(0,14,2.6,GOLD)
    elif s.action == 'splitMango':
        with stage(s):
            for i in (-1,1):
                with d.at(i*64*p,0,1,i*.17*p,i<0):
                    d.path(grad(0,-119,0,88,LIGHT,'#ffb42f','#cd5522'),
                           (0,-91),(79,-101,116,97,0,103),line=INK,w=3)
                    d.path('#6e9d32',(0,-86),(14,-148,54,-124,99,-143),(84,-99,43,-80,0,-86))
                    d.path('#ffdf60',(0,-65),(42,-12,32,40,0,88))
                    hands(d,122,74,.36,True)
    elif s.action == 'joinedChild':
        with stage(s):
            for side in (-1,1):
                with d.at(side*59*(1-p),0):
                    d.c.rectangle(-150 if side<0 else 0,-128,150,246)
                    d.c.clip()
                    cradle(d,0,0,1,s.t*phase(u,.69,.99),'#c14032')
            flash(d,0,0,phase(u,.46,.98),radius=153)
    elif s.action == 'discus':
        s.actor(0,.23,size=.68,pose='point')
        s.actor(1,.79,size=.67,pose='guard',tilt=.32*phase(u,.61,.88))
        a=phase(u,.17,.72)
        with d.at((.36+.44*a)*s.w,s.base-183*s.k,s.k*.69,sy=s.k*.29):
            with d.at(r=u*17):
                for j in range(22):
                    with d.at(r=j*pi/11):
                        d.path(GOLD,(0,-43),(22,-65),(11,-40),line=LIGHT,w=2)
                d.oval(0,0,40,40,None,gold(-44,44),20)
                d.oval(0,0,28,28,None,LIGHT,3)
            flash(d,0,0,phase(u,.58,.87),radius=149)
    elif s.action == 'falseFloor':
        a=phase(u,.24,.64)
        s.actor(0,.34+.26*p,.73+.24*a,.77,walk=.47*(1-a),tilt=-.49*a,mood='fear')
        with stage(s):
            surf(d,128,s.t)
            b=phase(u,.37,.97)
            if 0<b<1:
                for i in range(29):
                    d.oval(161*sin(i*41)*b,126-(113+66*cos(i*17))*sin(b*pi),4,10,WAVE)
    elif s.action == 'invitation':
        with stage(s):
            h=21+102*p
            d.path('#f4d389',(-93,-h),(93,-h),(93,h),(-93,h),line=GOLD,w=4)
            for y in (-h,h):
                d.stroke(INK,19,(-105,y),(105,y))
                d.stroke(GOLD,13,(-104,y),(104,y))
            for y in range(-88,89,16):
                if abs(y)<h-22:
                    d.stroke('#793929',3,(-60,y),(60-21*sin(y),y))
            d.oval(0,0,23,23,GARNET,GOLD,3)
            d.gem(0,0,1.9,GOLD)
            hands(d,-174,h,.05)
            hands(d,174,-h,.05,True)
    else:
        raise ValueError(s.action)
