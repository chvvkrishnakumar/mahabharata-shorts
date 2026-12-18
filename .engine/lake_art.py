"""Original layered illustrations for the Yaksha's choice."""
from math import sin, cos, pi
N='#091d2c'; H='#151a29'; G='#ffcf73'; C='#fff0bb'; R='#dc5036'; T='#46b7ab'; S='#be6543'
def p(d,f='none',c='none',w=0):
    return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def o(x,y,r,f,c='none',w=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
def g(x,y,s,a,rot=0,rev=False,alpha=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if rev else s} {s})" opacity="{alpha}">{a}</g>'
def ease(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)
def grad(k,a,b):
    return f'<linearGradient id="{k}" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def doc(a):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280"><defs>'+grad('dusk','#0b223a','#379699')+grad('dawn','#8d3343','#ffc36f')+grad('water','#32878a',N)+grad('gold','#fff3aa','#cd7529')+grad('robe','#df573a','#731e35')+'</defs>'+a+'</svg>'
def lotus(x,y,s,t):
    a=''
    for j in [-2,2,-1,1,0]:
        a+=g(0,0,1,p('M0 0 Q-39 -32 0 -87 Q39 -32 0 0', ['#ffe0a4','#fa9466','#d74945'][abs(j)],G,1.4),j*(20+17*t))
    return g(x,y,s,a)
def lake(warm=False):
    a=p('M0 0H720V1280H0Z','url(#dawn)' if warm else 'url(#dusk)')
    a+=o(400,402,203,'#ffda89' if warm else '#b6dfcc')+o(400,402,219,'none',C,1)
    a+=p('M0 400 Q137 334 271 512 Q480 403 535 474 L720 366 V740 H0Z','#427678')
    for x,y,s in [(565,528,.9),(635,530,.58),(480,550,.42)]:
        a+=g(x,y,s,p('M-44 0V-41H-33L-40 -50H-28L-33 -61H-22L-26 -73H-16L0 -104L16 -73H26L22 -61H33L28 -50H40L33 -41H44V0Z','#234e5d')+o(0,-110,5,G))
    a+=p('M0 480 Q200 563 380 550 Q644 500 720 526 V640H0Z','#153947')+p('M0 565H720V1280H0Z','url(#water)')
    for x,rev in [(0,False),(720,True)]:
        a+=g(x,0,1,p('M0 0 H170 Q24 69 81 217 Q181 389 63 590 L166 623 H0Z',N)+p('M20 201 Q103 80 306 73 Q112 123 89 264Z',N)+''.join(o(z,60+37*sin(z),76,N) for z in range(0,270,48))+''.join(p(f'M{z} 66 q-16 75 6 {85+z%113}', 'none',N,3) for z in range(90,270,33)),0,rev)
    return a
def halo(x,y,s,t):
    a=o(0,0,203,'none',G,2)+o(0,0,184,'none',G,1)
    petal=p('M0 -150 Q-51 -173 0 -229 Q51 -173 0 -150Z','none',G,1.6)+o(0,-236,3,G)
    return g(x,y,s,a+''.join(g(0,0,1,petal,j*15) for j in range(24)),t,alpha=.73)

colors={'king':'url(#robe)','yak':'#13736f','bhima':'#b04630','arjuna':'#3662a1','nakula':'#23857d','saha':'#99436d','kunti':'#b43639','madri':'#267d8b'}
def portrait(who,angle=0,blink=False,talk=0,smile=False):
    woman=who in ('kunti','madri')
    yak=who=='yak'
    robe=colors[who]
    skin={'king':'#b96141','arjuna':'#884437','bhima':'#995038','yak':'#46a29b','kunti':'#ce794c','madri':'#eb9460'}.get(who,'#d8814d')
    shadow='#216269' if yak else '#813938'
    body=p('M-52 64 Q-54 109 -110 124 Q-168 136 -178 234 L-174 900 H160 L144 211 Q136 133 53 116 L25 68Z',skin)
    body+=p('M-173 324 L149 226 159 900 -174 900Z',robe)
    body+=p('M-60 62 Q-39 100 -87 122 Q-34 158 54 120 L27 49Z',shadow)
    body+=p('M-99 126 Q-45 277 91 133 L132 160 Q64 309 -171 381 L-175 246 Q-179 146 -99 126Z',robe)
    body+=p('M-172 357 Q59 277 118 149 M-145 147 Q-79 298 100 141','none',G,5)
    body+=p('M-78 112 Q-4 244 69 122 M-78 124 Q-5 269 78 127','none',G,5)+o(6,197,14,G)+o(6,197,8,R)
    if woman:
        body+=p('M-118 -7 Q-215 127 -168 425 L-87 321 Q-152 146 -72 31Z',robe,G,5)
    face=o(-22,-22,99,H)+o(-88,-54,52,H)
    if not woman:
        face+=o(-65,-119,45,H)+p('M-111 -91 L-23 -105','none',G,9)
    face+=p('M-65 20 Q-82 -85 20 -88 Q80 -86 75 -20 L96 10 Q99 16 76 18 L76 52 Q72 93 25 79 Q-13 72 -44 30Z',skin)
    face+=p('M-68 4 Q-76 -111 22 -98 L69 -78 Q50 -55 5 -66 Q6 -34 -34 -17 L-37 17Z',H)
    if who in ('king','yak','bhima'):
        face+=p('M-41 -7 Q-21 52 27 53 Q68 70 77 49 Q82 89 28 113 Q-52 95 -47 0Z',H)
        face+=p('M78 27 Q54 17 34 29 Q17 41 1 28 Q11 59 49 39 L78 33Z',H)
    face+=o(-42,5,18,skin)+p('M-52 5 q9 -18 18 2','none',shadow,4)
    face+=o(-43,36,16,'none',G,5)+o(-43,54,6,G)
    face+=p('M13 -25 Q42 -44 62 -29 Q39 -32 13 -19Z',H)
    if not blink:
        face+=p('M20 -9 Q40 -22 59 -9 Q47 2 20 -9',C,H,2)+o(47,-10,6,H)+o(49,-12,1.8,C)
    else:
        face+=p('M20 -10 Q40 1 59 -10','none',H,4)
    face+=p(f'M49 {34 if smile else 42} Q64 {46+talk*11} 76 38 Q64 {39+talk*23} 49 {34 if smile else 42}Z',H,H,2)
    face+=o(61,-48,5,R) if woman else p('M54 -59 L59 -40 65 -60','none',C,3)
    if woman:
        face+=p('M-104 143 Q-195 -83 -57 -119 Q58 -150 81 -73 Q-45 -101 -104 143Z',robe,G,5)
        face+=p('M-91 -84 Q-31 -51 32 -85','none',G,4)+o(27,-72,8,G)+o(27,-72,4,R)
    elif yak:
        face+=p('M-114 -65 L-133 -155 -66 -118 -18 -215 28 -124 80 -170 74 -81Z','url(#gold)',G,3)
        face+=p('M-113 -65 Q-38 -98 74 -81','none',G,13)+p('M-18 -169 L7 -120 -17 -96 -42 -119Z','#167675',C,4)
    else:
        face+=p('M-107 -65 Q-8 -105 71 -72','none',G,6)+o(26,-84,9,G)+o(26,-84,5,R)
    return body+g(0,0,1,face,angle)

def hand(x,y,s,r,skin):
    return g(x,y,s,p('M-37 450 L-28 6 Q-52 -26 -39 -64 L-31 -81 Q-20 -87 -20 -74 L-22 -43 -15 -35 -11 -123 Q-5 -140 2 -121 L4 -55 13 -130 Q22 -143 26 -126 L22 -54 36 -114 Q46 -125 47 -105 L36 -42 52 -83 Q63 -91 63 -72 L51 -21 Q40 6 30 15 L44 450Z',skin)+p('M-31 21 L33 27 M-33 38 L34 44','none',G,10),r)
def scene(i,t,level):
    a=''
    wave=sin(pi*2*t)
    e=ease(t)
    blink=.43<t<.49
    for j in range(13):
        x=360+160*sin(j*7+t*.5)
        y=576+j*21
        a+=p(f'M{x-34} {y}h{65+25*sin(t*6+j)}','none','#81b4a0',3)
    if i in (0,2,10):
        if i==10:
            a+=halo(351,464,1.23,35*t)
            a+=g(360,526-126*e,1.7,lotus(0,0,1.33,e))
            for j in range(4):
                a+=o(360+(-1.5+j)*145*e,439-188*e+28*sin(t*5+j),8+14*e,C,G,6)
            a+=hand(202,663-48*e,1.14,39,'#46a29b')
            a+=hand(527,663-48*e,1.14,-39,'#46a29b')
        elif i!=2:
            a+=halo(351,373,1.27,12*t)+g(331,413+7*wave,1.48,portrait('yak',-5+10*e,blink,level if i==0 else 0))
            a+=hand(556,639-93*e,1.07,10-12*e,'#46a29b')
        else:
            a+=g(134,427,1.06,portrait('yak',5,blink))
            a+=g(595,526,1.39,portrait('king',22-17*e,blink),0,True)
    elif i==1:
        a+=g(355,276,.78,portrait('king',12+18*e,blink))
        for j,who in enumerate(['bhima','arjuna','nakula','saha']):
            left=j%2==0
            x=238 if left else 482
            y=526+212*(j//2)
            a+=g(x,y,.62,portrait(who,4,True),93 if left else -93,left)
    elif i in (3,7,9):
        s=2.02 if i==3 else 1.54
        a+=halo(302,411,1.14,-9*t)+g(303,412+8*wave,s,portrait('king',12-16*e,blink,level))
        if i==7:
            a+=hand(393,736-66*e,.94,-55,'#b96141')
        if i==9:
            a+=hand(497,682-96*e,1.04,32+12*e,'#b96141')
    elif i in (4,5):
        a+=halo(338,365,1.31,8*t)
        if i==4:
            a+=g(218+21*e,426,1.56,portrait('bhima',6-12*e,blink))
            a+=g(508,511,1,p('M0 -185 V427','none',G,24)+o(0,-174,99,'url(#gold)',G,6)+p('M0 -274 V-75 M0 -274 Q-99 -176 0 -75 M0 -274 Q99 -176 0 -75','none','#c57a32',6)+o(0,-285,17,G)+p('M-32 -62H32','none',G,12),-16+15*e)
            a+=p(f'M305 722 L{535-25*e} 612','none','#995038',68)+o(535-25*e,612,36,'#995038')
        else:
            a+=g(228,394,1.31,portrait('arjuna',4-7*e,blink))
            a+=p('M436 147 Q709 430 436 748','none','#944429',20)+p('M436 147 Q709 430 436 748','none',G,10)
            a+=p(f'M436 147 L{433-117*e} 519 436 748','none',C,3)
            a+=p(f'M146 611 L{435-117*e} 519','none','#884437',47)
            a+=g(435-117*e,519,1,p('M0 0H230','none',C,6)+p('M263 0L218 -17V17Z',G)+o(0,0,24,'#884437'))
            a+=p('M313 598 L551 467','none','#884437',55)+o(566,461,33,'#884437')
    elif i in (6,8):
        if i==6:
            a+=g(172,430,1.16,portrait('kunti',-5+10*e,blink))
            a+=g(549,430,1.16,portrait('madri',10-12*e,.65<t<.71),0,True)
        else:
            a+=halo(363,410,1.18,4*t)+g(356,421,1.79,portrait('madri',5+15*e,t>.55),0,True)
    else:
        for j,who in enumerate(['bhima','arjuna','nakula','saha']):
            rise=ease((t-.09*j)/.49)
            x=108+j*168
            y=728-rise*(314 if j in (1,2) else 222)
            a+=halo(x,y,.51,25*t)
            a+=g(x,y,.77,portrait(who,24*(1-rise),rise<.55,0,True),0,j>1)
    for j in range(14):
        a+=o((j*127+21+13*wave)%710,805-(j*79+140*t)%636,1.6+1.2*sin(j+t*6),G)
    for x,y,s in [(30,844,1.13),(145,880,.7),(592,866,.85),(703,821,1.2)]:
        a+=lotus(x,y+7*sin(x+t*5),s,e if i==11 else .66)
    return a

def crown():
    return (p('M-114 -58 L-128 -137 -73 -106 -23 -178 26 -109 75 -142 71 -71Z','url(#gold)',G,4)
            +p('M-116 -65 Q-24 -99 71 -72','none',C,9)
            +p('M-23 -148 L-2 -113 -23 -91 -44 -113Z','#19726e',C,4))

def palace(t):
    art=''
    for x,s in [(72,.62),(648,.62),(191,.9),(529,.9),(360,1.25)]:
        tower=p('M-91 0V-203H91V0Z','#802e39',G,3)
        tower+=p('M-99 -207 Q-109 -259 0 -309 Q109 -259 99 -207Z','url(#gold)')
        tower+=p('M0 -306v-62 M-99 -201H99','none',G,7)
        tower+=p(f'M3 -366 q28 {-10+7*sin(t*7)} 71 9 l-71 17Z',R)
        for dx in [-54,0,54]:
            tower+=g(dx,-64,1,p('M-18 0V-70Q-18 -88 0 -100Q18 -88 18 -70V0Z',N,G,3))
        art+=g(x,638,s,tower)
    art+=p('M0 618H720V708H0Z','#562536',G,4)
    for j in range(9):
        art+=g(18+j*86,697,1,p('M0 0V-35L26 -56 52 -35V0Z',N,G,2))
    return art

def vow_scene(shot,t,talk):
    e=ease(t)
    a=''
    if shot=='palace':
        a=palace(t)
    elif shot in ('prince','warrior','father'):
        dad=shot=='father'
        vow=shot=='warrior'
        x=424 if dad else 281
        a+=halo(x,376,1.26,12*t)
        angle=5-12*e if not vow else -3+20*e
        face=portrait('king' if dad else 'nakula',angle,.42<t<.47,talk)
        if dad or not vow:
            face+=g(0,0,1,crown(),angle)
        a+=g(x,398,1.56,face,0,dad)
        if vow:
            a+=g(517,475+170*e,.99,crown(),10*e)
            a+=hand(457,552+170*e,.9,54,'#d8814d')
        if dad:
            a+=hand(208,700-128*e,.9,-34,'#b96141')
    elif shot=='river':
        a+=p('M0 500 Q158 652 430 534 T750 472V920H0Z','#1a5966')
        for j in range(21):
            x=((100*j+276*t)%870)-115
            a+=p(f'M{x} {558+14*j} q42 -14 85 0 t85 0','none','#69baba',3)
        a+=g(244,420,.98,portrait('nakula',8+11*e,.25<t<.88))
        a+=hand(404,557-95*e,.81,-5,'#d8814d')
        a+=lotus(570-58*t,721+7*sin(7*t),.92,e)
    else:
        a+=halo(360,388,1.24,44*t)
        a+=g(375,460-65*e,1.6,crown(),-8+16*e)
        a+=p('M360 523V734','none',G,3)
        a+=lotus(360,775,1.71,e)
    for j in range(26):
        a+=o((j*139+22*sin(6*t+j))%720,817-(j*67+134*t)%694,2+sin(j+8*t),G)
    return a
