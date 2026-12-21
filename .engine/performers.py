"""Articulated ink-and-gold figures. Local coordinates are in stage units, feet at zero."""
from contextlib import contextmanager
from functools import lru_cache
from math import sin, cos, pi, atan2, hypot, sqrt
import cairocffi as cairo
from epic import CAST
STAGE_CAST = {**CAST, 'hermit':('king','#b35227',0,'silver'), 'yaksha':('king','#167c77',0,'crown')}

INK='#231328'
LIGHT='#fff1ab'
GOLD='#ecac40'
GARNET='#ad1933'
HAIR='#171329'

# Additional named roles in narration. Keep the speech lexicon and assigned voices intact.
for role,robe,style in [
    ('nala','#c45526','crown'),('pushkara','#5f334c','wrap'),('bahuka','#906239','wrap'),
    ('satyavan','#488067','wrap'),('yama','#52337a','crown'),('parikshit','#944d8b','crown'),
    ('janamejaya','#31388f','crown'),('astika','#d77034','sage'),('adhiratha','#954829','wrap'),
    ('jayadratha','#836135','crown'),('sanjaya','#336683','wrap'),('drupada','#6d2e27','crown'),
    ('virata','#37584d','crown'),('shamika','#a75035','silver'),('vaishampayana','#b47939','sage')]:
    STAGE_CAST[role]=('king',robe,0,style)
for role,robe in [('damayanti','#9d2751'),('savitri','#278263'),('radha','#7a3971'),
                  ('duhshala','#c6575c'),('uttara','#a84039'),('ulupi','#1d7679')]:
    STAGE_CAST[role]=('madri',robe,0,'hair')


@lru_cache(512)
def rgb(h):
    return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))

def tint(h,k):
    return '#'+''.join(f'{min(255,int(v*k*255)):02x}' for v in rgb(h))

def grad(x,y,X,Y,*stops):
    pat=cairo.LinearGradient(x,y,X,Y)
    for i,c in enumerate(stops):pat.add_color_stop_rgb(i/(len(stops)-1),*rgb(c))
    return pat

def gold(a,b):
    return grad(a,0,b,0,'#95411d','#ffd366','#ad591d','#ffeb86','#ce792c')

class Pen:
    def __init__(self,c):
        self.c=c
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)

    @contextmanager
    def at(self,x=0,y=0,s=1,r=0,flip=False,sy=None):
        c=self.c
        c.save()
        c.translate(x,y)
        c.rotate(r)
        c.scale(-s if flip else s,s if sy is None else sy)
        try:yield
        finally:c.restore()

    def color(self,col):
        if isinstance(col,str):self.c.set_source_rgb(*rgb(col))
        elif isinstance(col,tuple):self.c.set_source_rgba(*col)
        else:self.c.set_source(col)

    def finish(self,fill,stroke,size):
        c=self.c
        if fill is not None:
            self.color(fill)
            if stroke:c.fill_preserve()
            else:c.fill()
        if stroke:
            self.color(stroke)
            c.set_line_width(size)
            c.stroke()

    def path(self,fill,*points,line=None,w=1):
        c=self.c
        c.move_to(*points[0])
        for p in points[1:]:
            if len(p)==2:c.line_to(*p)
            else:c.curve_to(*p)
        if fill is not None:c.close_path()
        self.finish(fill,line,w)

    def oval(self,x,y,a,b,col,line=None,w=1):
        c=self.c
        with self.at(x,y,a,sy=b):
            c.arc(0,0,1,0,pi*2)
        self.finish(col,line,w)

    def stroke(self,col,w,*points):
        self.path(None,*points,line=col,w=w)

    def gem(self,x,y,s=1,color=GARNET):
        with self.at(x,y,s):
            self.path(color,(0,-9),(6,0),(0,9),(-6,0),line=LIGHT,w=1.3)
            self.path('#ffffff',(-1,-6),(1,-3),(-2,0))

def diadem(d,kind,cloth):
    if kind=='wrap':
        d.path(cloth,(-31,-12),(-29,-51,14,-48,31,-23),(30,-10),(7,-25,-9,-11,-31,-12),line=INK,w=1.6)
        for y in [-23,-18]:d.stroke(GOLD,1.6,(-30,y),(-7,y-8,8,y+1,25,y-7))
        d.gem(12,-22,.58)
        return
    if kind in ('silver','sage','veil','hair'):return
    tall=kind in ('crown','pale','sun','closed','peacock')
    with d.at(0,-14,1,sy=1 if tall else .48):
        d.path(gold(-34,31),(-31,5),(-39,-30),(-23,-22),(-20,-44),(-6,-35),(5,-66),(17,-37),(23,-47),(23,-26),(33,-32),(28,5),(12,-5,-11,-5,-31,5),line=INK,w=1.75)
        for x,y in [(-26,-14),(-15,-25),(5,-41),(19,-28),(26,-17)]:
            d.path('#af511d',(x-6,-5),(x-5,y+6),(x,y-7),(x+5,y+7),(x+4,-6),line=LIGHT,w=1)
        d.stroke('#904117',8,(-30,-1),(-9,-13,16,-11,29,-3))
        d.stroke(LIGHT,2,(-31,-4),(-14,-14,19,-13,29,-6))
        for x in range(-26,30,5):d.oval(x,-6+x*x/125,1.6,1.6,LIGHT)
        d.gem(6,-15,1.18)
        d.oval(5,-64,3.4,4,LIGHT)
        if kind=='peacock':
            with d.at(-9,-33,.86,-.64):
                for i,col in enumerate(['#0a514a','#27b592','#eec156','#286cce','#14233f']):
                    d.oval(0,-19+i,16-i*3,26-i*5,col)

def head(d,who,skin,cloth,kind,woman,t,speech,feel,seed):
    child=kind=="child"
    shade=tint(skin,.67)
    grey=kind=='silver'
    hair='#dad3c7' if grey else HAIR
    sad=feel in ('grief','fear')
    stern=feel in ('rage','focus')
    wide=feel=='fear'
    if not child and who in ('pandu','karna','arjuna','abhimanyu','krishna','devavrata','bhishma','draupadi','ekalavya','ganga'):
        for j in range(5):
            wing=sin(t*4+j*.9)*8
            d.path(hair,(-26,-16+j*3),(-52,33,-76,11+wing,-97+j*4,45+wing+j*9),
                   (-63,22+wing+j*11,-51,66+j*7,-15,15+j*3),line='#382033',w=.95)
            d.stroke('#4b2b37',1,(-29,2),(-55,26,-54,11+j*10,-84+j*4,37+j*9+wing))
    if kind in ('sage','silver') or who in ('arjuna','ekalavya','ganga'):
        d.oval(-15,-31,23,20,hair,INK,1.2)
        d.stroke(GOLD,3,(-32,-23),(-10,-30))
    d.path(hair,(-30,31),(-56,-10,-31,-54,10,-37),(42,-31,36,8,22,19),(-4,30),(-35,51,-49,57,-52,49),(-34,42,-34,37,-30,31),line=INK,w=1.6)
    jaw=12 if woman else 16+seed%4
    d.path(grad(-23,-14,31,8,shade,skin,tint(skin,1.26)),(-20,-15),(-9,-34,24,-31,29,-12),(30,1),(34,9,31,19,26,23),(jaw,34),(9,35,-12,25,-19,11),(-24,10),line=INK,w=1.1)
    d.path(shade,(-21,-9),(-7,6),(-10,19,1,28,jaw,34),(-9,27,-21,17,-21,-9))
    d.path(hair,(-29,14),(-38,-41,12,-40,29,-19),(4,-18,2,-22,-10,-7),(-13,3),(-18,-4),(-21,12))
    d.oval(-18,8,5.8,8,skin,shade,1)
    d.stroke(shade,1.5,(-20,6),(-17,3,-15,6,-16,10))
    d.oval(-18,19,4,6,GOLD,INK,1)
    d.oval(-18,19,2.5,3.8,LIGHT)
    d.gem(-18,26,.48,cloth)
    if kind=='veil':
        d.path('#321933',(-22,-7),(29,-10),(32,6),(-19,10),line=GOLD,w=1)
        d.stroke('#754061',2,(-14,6),(29,0))
    else:
        blink=(t+seed*.37)%3.23
        for x,a in [(2,1),(23,.67)]:
            with d.at(x,2,a,sy=1):
                furrow=(.28 if stern else -.29 if sad else .03)*(1 if x==2 else -1)
                with d.at(0,-7-(2 if wide else 0),1,furrow):
                    d.path(hair,(-10,2),(-7,-2,3,-4,9,-1),(10,1),(0,0,-3,-1,-10,2))
                if kind=='closed' or feel=='asleep' or blink<.105:
                    d.stroke(INK,1.8,(-8,0),(-3,3,4,3,8,0))
                else:
                    with d.at(0,0,1,sy=1.25 if wide else .7 if stern else .92):
                        d.path('#fff2db',(-8,-1),(-2,-6,5,-5,8,0),(4,5,-3,5,-8,-1),line=INK,w=.8)
                        pupil=2+.74*sin(1.9*t+seed)
                        d.oval(pupil,0,3.6,4.2,'#59231c',INK,.7)
                        d.oval(pupil+.5,0,2.2,3.4,INK)
                        d.oval(pupil-.7,-1.6,1.1,1.1,'#ffffff')
                        d.stroke(INK,1.7,(-10,-2),(-3,-4,4,-6,8,0))
    if woman:d.oval(14,-10,2.4,2.8,GARNET)
    else:
        d.stroke('#f9de9f',2.7,(12,-15),(13,-7))
        d.stroke('#c83b24',1.3,(13,-15),(14,-8))
    d.path(shade,(14,2),(20,12),(13,14),(10,13))
    d.stroke('#6d312b',.85,(10,12),(12,14,14,14,17,12))
    if kind in ('sage','silver') or who in ('shakuni','fisherman'):
        d.path(hair,(-14,12),(-7,27,12,20,18,23),(28,23),(29,53,12,57,21,68),(-8,59,-17,36,-14,12),line=INK,w=1.1)
        for x in [-9,-1,6]:d.stroke(tint(hair,1.45),1.25,(x,29),(x,44,11,51,12,54))
    if speech>.10:
        d.oval(14,21,6.7,1.3+4*speech,'#521c25',INK,.8)
        d.stroke('#fff6db',1.6,(10,20-speech*2),(18,20-speech*2))
    else:
        y=23 if sad else 20 if stern else 18
        d.stroke('#982d35' if woman else '#642027',2.6 if woman else 1.5,(6,y),(12,20,19,20,22,y+1))
    if not child and not woman and who not in ('krishna','arjuna','abhimanyu','nakula','sahadeva','ekalavya','devavrata','karna'):
        d.path(hair,(14,16),(1,12,2,23,-7,17),(-3,27,6,20,14,18),(18,17,26,25,30,15),(24,20,22,12,14,16))
    if child:
        d.path(hair,(-29,0),(-42,-59,14,-44,32,-27),(18,-30,34,-20,25,-14),
               (16,-16,17,-26,7,-23),(0,-14,-11,-11,-15,-5),(-16,1))
        d.stroke(GOLD,2,(-26,-16),(-12,-14,5,-27,26,-18))
    else:diadem(d,kind,cloth)

def arrow(d,x,y,length):
    d.stroke('#3d1a1b',4,(x,y),(x+length,y))
    d.stroke(LIGHT,1.5,(x,y-1),(x+length,y-1))
    for side in [-1,1]:
        d.path('#e24125',(x,y),(x-5,y+7*side),(x+19,y+6*side),(x+27,y),line=GOLD,w=.65)
    with d.at(x+length,y):
        d.path('#e4fafa',(-15,-7),(8,0),(-15,7),(-11,0),line=INK,w=1)
        d.path('#487381',(-11,0),(8,0),(-15,7))

def bow(d,x,y,pull,release):
    with d.at(x,y):
        for sign in (1,-1):
            with d.at(sy=sign):
                for col,w in [(INK,9),(GOLD,6),(LIGHT,1.8)]:
                    d.stroke(col,w,(0,0),(18,-56,-49,-71,-47,-112),(-43,-120,-39,-118,-37,-116))
                d.stroke('#ffeab8',1.25,(-47,-112),(pull-x,0))
                for j in [13,18,23]:d.stroke('#492534',2,(-4,-j),(5,-j))
        if not release:arrow(d,pull-x,-2,160)

def limb(d,a,b,c,skin,thick):
    for ink,w in [(INK,thick+3),(tint(skin,.69),thick),(skin,thick*.8)]:
        d.stroke(ink,w,a,b)
        d.stroke(ink,w*.84,b,c)
    d.stroke(tint(skin,1.22),thick*.17,(a[0],a[1]-thick*.3),(b[0],b[1]-thick*.3))

# Start and finish of each hand relative to the feet, and height of its arc.
GESTURES = {
    'offer': ((60,-182,129,-220,-12),(-12,-178,51,-212,-9)),
    'point': ((54,-175,144,-265,-28),(-48,-153,-16,-195,12)),
    'guard': ((91,-191,76,-282,12),(-32,-157,35,-226,-19)),
    'lift': ((78,-184,65,-345,-19),(-9,-180,-26,-338,-5)),
    'drawSword': ((39,-163,71,-327,-35),(-32,-172,7,-186,13)),
    'strike': ((71,-327,142,-219,-21),(-63,-151,13,-222,4)),
    'pray': ((78,-180,36,-265,-12),(-32,-165,27,-265,-5)),
    'reach': ((69,-150,142,-232,-29),(-28,-174,37,-201,17)),
    'shield': ((96,-170,114,-252,-8),(-17,-165,45,-224,8)),
    'grief': ((64,-168,29,-303,-22),(-24,-181,21,-240,2)),
    'pull': ((140,-236,56,-226,-20),(49,-224,-6,-206,-6)),
    'push': ((56,-201,143,-239,7),(1,-202,62,-236,5)),
}


def warrior(d,who,x,y,s,flip,t,u,pose='rest',speech=0,feel='quiet',walk=0,child=False,bend=0,nod=0):
    base,cloth,_,kind=STAGE_CAST[who]
    woman=base in ('madri','kunti')
    sage=kind in ('sage','silver')
    seed=sum(map(ord,who))
    skin=('#32958b' if who=='yaksha' else '#226d98' if who=='krishna' else '#cf895a' if who=='pandu' else
          ['#ba663f','#ae5937','#d87c4b','#98513a','#cc7547'][seed%5])
    if woman and not kind:kind='hair'
    if who in ('ekalavya','attendant'):kind='hair'
    if child:kind='child'
    thick=base=='bhima'
    shape=1.17 if thick else .85 if woman else 1.
    phase=7*t
    stride=sin(phase)*walk
    hurt=feel in ('grief','fear')
    aiming=pose in ('aim','release')
    dy=bend*77+abs(stride)*5+sin(3*t+seed)*1.7
    metal=gold(-50,48)
    with d.at(x,y,s,flip=flip):
        d.oval(0,-1,81,10,(.08,.03,.08,.38))
        for side in [-1,1]:
            toe=side*(31+stride*45)+(17 if aiming and side>0 else 0)
            foot=(toe-54*bend,-10-23*walk*max(0,side*cos(phase)))
            knee=(toe*.55+17+stride*side*13+38*bend,-74+dy-19*bend)
            hip=(side*14,-151+dy)
            limb(d,hip,knee,foot,skin,26)
            d.stroke(gold(toe-10,toe+10),10,(toe,foot[1]-8),(toe,foot[1]-22))
            with d.at(*foot):
                d.path('#4a2530',(-11,-3),(7,-5),(14,4),(30,5),(30,10),(-11,10),line=INK,w=1)
                d.stroke(GOLD,2,(-10,7),(28,7))
            if not woman:
                d.path(grad(-46,0,51,0,tint(cloth,.53),cloth,tint(cloth,1.4),cloth),
                       (hip[0]-17,hip[1]-15),(hip[0]+22,hip[1]-12),(knee[0]+23,knee[1]-7),
                       (knee[0]+12,knee[1]+17),(knee[0]-17,knee[1]+11),line=INK,w=2)
                d.stroke(GOLD,3,(knee[0]-16,knee[1]+6),(knee[0]+14,knee[1]+11))
        with d.at(0,dy,1,.06 if aiming else -.04 if hurt else 0):
            wind=sin(4*t+seed)*12
            d.path(grad(-108,0,-23,0,tint(cloth,.38),tint(cloth,1.35),cloth),
                   (-24,-260),(-90,-225,-56,-106,-123+wind,-64),(-44,-47,-62,-44,14,-50),
                   (18,-103),(32,-236),line=GOLD,w=2.5)
            for j in range(3):
                d.stroke(tint(cloth,.55),2,(-25,-243),(-64,-219,-45-j*9,-103,-108+wind+j*22,-66))
            if woman or sage:
                with d.at(sy=1-bend*.49):
                    d.path(grad(-55,0,47,0,tint(cloth,.5),cloth,tint(cloth,1.45),cloth),
                       (-32,-169),(-51,-80,-36,-58,-57,-13),(0,-7,29,-5,57,-13),(27,-163),line=INK,w=2)
                    for k in range(-3,4):d.stroke(tint(cloth,.6),2,(k*5,-146),(k*12+stride*6,-19))
                    d.stroke(GOLD,5,(-53,-22),(-7,-15,25,-14,52,-22))
            pull=52-45*u if pose=='aim' else 7+76*min(1,u*6)
            released=pose=='release' and u>.045
            def arm(side):
                shoulder=(side*40*shape,-246)
                if aiming:
                    if side==1:elbow,hand=(89,-257),(141,-272)
                    else:elbow,hand=(-65,-261),(pull if not released else -34,-272 if not released else -259)
                else:
                    gesture=sin(pi*u)*(.65+.23*sin(t*5)) if pose=='speak' else 0
                    if pose=='warn':gesture=.96+.06*sin(t*5)
                    if pose=='heart':gesture=.94
                    a=.15+side*stride*.62+gesture*.58
                    elbow=(shoulder[0]+sin(a)*53,-246+cos(a)*53)
                    angle=.26+a*.6+gesture*(2 if side==1 else 1.35)
                    hand=(elbow[0]+sin(angle)*49,elbow[1]+cos(angle)*49)
                    if pose=='open':
                        elbow=(side*77,-225)
                        hand=(side*(102+10*u),-202+11*sin(u*pi))
                    if pose=='hold' and side<0:hand=(54,-218)
                    if pose=='heart' and side<0:hand=(6,-233)
                    if pose=='warn' and side>0:hand=(96,-282)
                    if pose in GESTURES:
                        target=GESTURES[pose][int(side<0)]
                        if target:
                            x0,y0,x1,y1,arc=target
                            hand=(x0+(x1-x0)*u,y0+(y1-y0)*u+arc*sin(pi*u))
                            # Two-link elbow follows the moving wrist along its arc.
                            dx,dy=hand[0]-shoulder[0],hand[1]-shoulder[1]
                            length=max(1,hypot(dx,dy))
                            b=sqrt(max(0,55**2-(length/2)**2))/length
                            if dx<0:b=-b
                            elbow=(shoulder[0]+dx/2-dy*b,shoulder[1]+dy/2+dx*b)
                            if side>0 and pose in ('drawSword','strike'):
                                with d.at(*hand,r=(-.6+2.05*u if pose=='strike' else 1.48-1.96*u)):
                                    d.stroke(INK,10,(0,10),(0,-34))
                                    d.stroke(GOLD,7,(-21,-28),(21,-28))
                                    d.path(grad(-10,0,10,0,'#b0d0dd','#fffbed','#5680ae'),(-10,-31),(-5,-144),(0,-166),(9,-138),(10,-31),line=INK,w=2)
                            if side>0 and pose=='shield':
                                with d.at(*hand):
                                    d.oval(0,0,53,82,gold(-55,55),INK,3)
                                    d.oval(0,0,45,73,cloth,LIGHT,2)
                                    for j in range(10):d.gem(36*sin(j*pi/5),62*cos(j*pi/5),.75,GOLD)
                                    d.oval(0,0,21,29,gold(-20,20),GOLD,2)
                limb(d,shoulder,elbow,hand,skin,18 if woman else 24)
                with d.at(*shoulder,r=atan2(elbow[1]-shoulder[1],elbow[0]-shoulder[0])-pi/2):
                    d.path(cloth if woman or sage or child else gold(-21,21),(-20,17),(-26,-27,25,-27,20,17),(14,24,-9,24,-20,17),line=INK,w=1.4)
                    d.stroke(GOLD,3,(-17,15),(12,16))
                    for j in range(-2,3):
                        d.oval(7*j,11-abs(j)*2,1.5,1.5,LIGHT)
                    d.gem(0,4,.72,cloth)
                with d.at(*hand,r=atan2(hand[1]-elbow[1],hand[0]-elbow[0])-pi/2):
                    d.path(gold(-11,11),(-11,-30),(11,-30),(9,-6),(-9,-6),line=INK,w=1)
                    d.gem(0,-19,.48,cloth)
                    d.oval(0,4,9,12,skin,INK,1)
                    for i in [-6,-2,2,6]:
                        h=11 if aiming else 27 if pose in ('warn','point') and i==6 else 17-abs(i)*.6
                        d.stroke(tint(skin,.64),4.4,(i,6),(i,h))
                        d.stroke(skin,3.4,(i,6),(i,h-1))
                    d.oval(-7,3,4,7,skin)
            if aiming:bow(d,141,-272,pull,released)
            arm(1)
            with d.at(s=shape,sy=1):
                d.path(grad(-40,0,39,0,tint(cloth,.5),cloth,tint(cloth,1.4),cloth),
                       (-28,-153),(-30,-203),(-52,-233),(-44,-261),(0,-276),(44,-261),
                       (50,-229),(31,-202),(30,-153),line=INK,w=2)
                if not woman and not sage and not child:
                    d.path(metal,(-42,-255),(0,-263),(43,-252),(40,-218),(0,-190),(-40,-218),line=INK,w=1.3)
                    for j in range(3):
                        d.stroke('#88401d',2,(-36,-236+8*j),(0,-215+8*j),(36,-236+8*j))
                        d.stroke(LIGHT,1.1,(-36,-234+8*j),(0,-213+8*j),(36,-234+8*j))
                if not woman and not sage and not child:
                    for side in (-1,1):
                        for j in range(7):
                            d.oval(side*(4+j*5),-218-j*2.9,1.65,1.65,LIGHT)
                d.path(cloth,(-39,-256),(-27,-263),(35,-188),(32,-164),line=GOLD,w=2)
                for j in range(5):
                    d.gem(-23+j*12,-241+j*14,.45,'#8c1422')
                d.path(metal,(-34,-176),(34,-176),(34,-156),(-34,-156),line=INK,w=1.6)
                for i in range(-3,4):d.gem(i*10,-166,.66,cloth)
                d.path(cloth,(-12,-156),(12,-156),(19+wind*.25,-76),(4+wind*.25,-62),(-20+wind*.25,-76),line=GOLD,w=2)
                d.gem(0,-96,1.25,GARNET)
            d.stroke(skin,32,(0,-285),(0,-266))
            for i in range(2):
                d.stroke(LIGHT,3,(-26,-263),(-24,-235+i*17,22,-235+i*17,26,-263))
            for j in range(-5,6):
                d.oval(j*4.5,-233-j*j*.83,2.25,2.15,LIGHT,'#99602c',.6)
            d.gem(2,-231,1.1)
            if woman:
                d.path(tint(cloth,.75),(-32,-320),(-58,-288,-54,-189,-75+wind,-149),(-44,-159),(-16,-275),line=GOLD,w=1.8)
            with d.at(2,-310,1.42 if child else 1.13 if thick else 1.06,nod+(.14 if hurt else -.05+.033*sin(t*3+seed))):
                head(d,who,skin,cloth,kind,woman,t,speech,feel,seed)
            arm(-1)
