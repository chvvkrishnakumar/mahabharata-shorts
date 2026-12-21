"""Hastinapura and the river, Chapters 1–10."""
from math import sin, cos, pi
from performers import GOLD, INK, LIGHT, GARNET, gold, grad, diadem, arrow
from props import lotus, cradle, stag

EXTRA={
    'vasu':('arjuna','#4567ac',0,'wing'), 'bharata':('bhima','#c04a25',0,'crown'),
    'kuru':('bhima','#993256',0,'wrap'), 'shakuntala':('kunti','#287450',0,'hair'),
    'dushyanta':('king','#6d428c',0,'crown'), 'indra':('king','#4d96ac',17,'crown')
}
WATER='#91f7ed'


def shine(d,x,y,k):
    if k<=0:return
    with d.at(x,y,k):
        for r in (48,31,18):d.oval(0,0,r,r,(1,.72,.23,.18))
        d.path(LIGHT,(0,-22),(5,-4),(19,0),(4,4),(0,22),(-4,4),(-19,0),(-4,-4))


def play(s):
    d,u,t,p,a=s.d,s.u,s.t,s.move,s.action
    def center(y=.43,k=1):
        return d.at(s.cx,y*s.h,s.k*k)
    if a=='unroll':
        with center(.41,1.18):
            w=32+112*min(1,p*2)
            with d.at(r=-.13+.13*p):
                d.path(grad(0,-105,0,104,'#b97e36','#fff1c3','#ebbc6e'),(-w,-98),(w,-98),(w,98),(-w,98),line=INK,w=2)
                for i in [-1,1]:
                    with d.at(i*w,0,1,i*p*.04):
                        d.stroke(GOLD,11,(0,-118),(0,118))
                        d.stroke(gold(-12,12),24,(0,-103),(0,103))
                        for y in (-118,118):d.gem(0,y,1.15)
                with d.at(0,14,.6+.7*p):
                    diadem(d,'crown',GARNET)
                for j in range(4):
                    span=(w-22)*min(1,max(0,p*3-.45*j))
                    d.stroke('#71341e',3,(-w+22,32+13*j),(-w+22+2*span,32+13*j))
                shine(d,0,14-78*(.6+.7*p),sin(pi*p)*1.6)
    elif a in ('lineage','branch'):
        with center(.48):
            for i in range(3):
                top=105-68*i
                f=max(0,min(1,3*u-i))
                for j in (-1,1):
                    x=j*(48+39*i)*f
                    d.stroke('#432133',11,(0,top),(0,top-72*f))
                    d.stroke(GOLD,6,(0,top),(0,top-45*f,x*.68,top-18*f,x,top-70*f))
                    if f>.02:
                        if a=='branch':lotus(d,x,top-68*f,.28*f,f)
                        else:
                            with d.at(x,top-68*f,.46*f):diadem(d,'crown',GOLD)
                    shine(d,x,top-70*f,f)
            if a=='branch':s.actor(0,.5,.75,.57,pose='heart')
    elif a=='wed':
        for j in (0,1):
            s.actor(j,.5+(2*j-1)*(.28-.15*p),.74,.86,bool(j),'offer',1-p)
        with center(.61,.86):
            d.oval(0,48,82,15,gold(-80,80),INK,3)
            for i in range(-3,4):
                x=i*14
                d.path('#ff9722' if i%2 else LIGHT,(x-16,42),(x-29,-6,x,-14,x+17*sin(t*6+i),-66+abs(i)*21+11*cos(t*4+i)),(x+16,29),(x,48))
    elif a in ('lotusBirth','carry'):
        s.actor(0,.25+.27*p if a=='carry' else .49,.73,.87,pose='offer',walk=.84 if a=='carry' else 0)
        if a=='carry':s.actor(1,.83,.67,.6,True,'grief')
        with center(.57):
            if a=='lotusBirth':
                lotus(d,0,62,.94,p)
                cradle(d,0,17-63*p,.55,t,'#3569c4')
                shine(d,-21,4-64*p,1.4*sin(pi*p))
            else:
                wrist=(.25+.27*p)*s.w/s.k-s.cx/s.k+.87*(60+69*p)
                cradle(d,wrist-9,.16*s.h/s.k-.87*(182+38*p)+3*sin(6*t),.49,t,'#477397')
    elif a=='ripples':
        with center(.52):
            for i in range(7):
                f=max(0,min(1,u*1.8-i*.13))
                x=122*sin(i*2.6)
                y=82-35*i
                if f>0:
                    d.oval(x,y,4+72*f,1+16*f,None,(.8,1,1,1-f*.88),3)
                    shine(d,x,y-98*f,sin(pi*f))
    elif a=='stop':
        s.actor(1,.74,.71,.78,True,'hold',tilt=-.05*p)
        s.actor(0,.04+.37*min(1,p*1.5),.8,1.02,False,'push',1-p,v=min(1,2*u),tilt=.16*sin(pi*u))
    elif a=='theft':
        s.actor(0,.35+.52*p,.67,.66,False,'pull',.94)
        with center(.56,.74):
            with d.at(-169+253*p,0):
                for j in range(4):
                    x=(1 if j%2 else -1)*(60+14*(j//2))
                    d.stroke('#e4c098',13,(x,2),(x+24*sin(8*t+j),75-14*max(0,cos(8*t+j))))
                d.oval(0,-13,96,51,'#f3dcaf',INK,3)
                with d.at(91,-48,1,.13*cos(t*4)):
                    for j in (-1,1):d.stroke(LIGHT,8,(13*j,-12),(35*j,-55))
                    d.oval(0,0,33,39,'#ead8bd',INK,3)
                    d.oval(17,24,27,16,'#ba7d62',INK,3)
                    d.oval(7,-4,5,5,INK)
                    d.stroke(GOLD,3,(21,27),(108,-38))
    elif a=='stars':
        s.actor(0,.49,.79,.75,pose='lift')
        with center():
            for j in range(8):
                f=p if j!=3 else 0
                shine(d,(j-3.5)*(24+21*f),-13-164*f+29*cos(j+t),1.2+.4*sin(t+j))
    elif a=='dam':
        with center(.49):
            for i in range(17):
                f=min(1,max(0,u*3-i*.11))
                with d.at(-146+i*18,-340+252*f,1,pi*.5+.09*cos(i)):
                    arrow(d,0,0,181)
                    if f>.8:shine(d,180,0,1-f+.22)
            for j in range(16):
                y=20-5*j+11*sin(j+t*4)
                x=-200+(t*135+j*53)%170
                d.stroke(WATER,4,(x,y),(x+33,y-5,x+40,y+7,x+72,y))
                d.oval(-110+9*j,y-47*p*abs(sin(3*t+j)),3,4,LIGHT)
    elif a=='cub':
        s.actor(0,.27,.7,1.07,False,'reach',tilt=.16*p)
        with center(.52):
            with d.at(77,0,.89,-.24*p):
                for j in (-1,1):d.oval(52*j,-54,21,23,'#d77623',INK,3)
                d.oval(0,-4,74,75,'#e89f43',INK,3)
                d.oval(0,28,49,19+19*p,INK)
                for j in (-1,1):
                    d.oval(j*28,-23,8,10,INK)
                    d.oval(j*23,5,30,20,'#fee5b9')
                    for i in range(3):
                        x=(10+11*i)*j
                        d.path(LIGHT,(x-5,22),(x,26+10*p),(x+5,22))
                d.oval(0,-6,17,10,INK)
    elif a=='plough':
        x=.16+.43*u
        grip=.83*(56+87*p)
        with d.at(x*s.w,.71*s.h,s.k):
            d.stroke('#442019',15,(-x*s.w/s.k,8),(grip+31,8))
            d.stroke('#a46230',12,(grip,-203),(grip+31,0),(grip+78,14))
            d.path(grad(0,-26,0,12,'#fbeabf','#617189'),
                   (grip+27,-24),(grip+82,13),(grip+22,8),line=INK,w=2)
            for j in range(16):
                f=(u*3+j*.15)%1
                d.oval(grip+48-60*f,8-32*sin(pi*f),5,4,'#794120')
        s.actor(0,x,.71,.83,False,'push',walk=1)
    elif a=='harvest':
        with center(.69):
            for j in range(17):
                x=j*27-214
                y=-max(0,min(1,u*2-j*.06))*(127+46*cos(j))
                d.stroke('#97aa3a',4,(x,10),(x+8*sin(t+j),y))
                for i in range(5):d.oval(x+7*(-1)**i,y+i*7,6,10,GOLD)
    elif a=='price':
        s.actor(0,.27,.8,1.04,False,'pull')
        with center(.43):
            with d.at(78-68*p,36+27*p,1.46,-.46*p):diadem(d,'crown',GOLD)
    elif a=='shower':
        s.actor(0,.5,.76,.96,pose='lift',v=1-.53*p)
        with center():
            for i in range(63):
                with d.at(i*79%400-200+17*cos(t+i),(i*59+u*396)%531-300,1,t+i):
                    d.path('#f77480' if i%2 else LIGHT,(-7,1),(-5,-14,7,-9,11,3),(5,10,-9,8,-7,1))
    elif a=='arrows':
        with center(.51):
            for i in range(17):
                with d.at(i*20-160,135-32*sin(i),1,-pi/2):
                    arrow(d,0,0,124+61*p)
    elif a=='hour':
        with center():
            for i in [-1,1]:
                with d.at(sy=i):
                    d.path((.4,.8,.95,.25),(-77,117),(0,0),(77,117),line=LIGHT,w=3)
                    d.stroke(gold(-90,90),15,(-89,123),(89,123))
            d.path(GOLD,(-61*(1-u),-96*(1-u)),(0,0),(61*(1-u),-96*(1-u)))
            d.stroke(GOLD,3,(0,0),(0,115))
            d.path(GOLD,(-72,111),(0,109-53*p),(72,111))
    elif a=='volley':
        for j in (0,1):
            s.actor(j,.15+.7*j,.7,.56,bool(j),'release',v=min(1,u*5))
            with center():
                for i in range(4):
                    with d.at((1-2*j)*(-100+340*((u*1.7-i*.24)%1)),34*j-25*i,.62,.07*sin(i),bool(j)):
                        arrow(d,0,0,108)
    else:raise ValueError(a)
