"""Scene renderer for both the portrait and landscape Mahabharatam editions."""
from functools import lru_cache
from math import sin, cos, pi
from pathlib import Path
import cairocffi as cairo
from PIL import Image,ImageDraw
from performers import Pen, warrior, arrow, diadem, gold, GOLD,LIGHT,INK
from props import stag, chariot, wheel, dice, lotus, horse, target, serpent, cradle
from storypot import font,fit
from direction.motion import Scene

ART=Path(__file__).with_name('art')
ATLAS=['hall','river','forest','war','mountain','night','garden','lake','deep']

def smooth(u):
    v=min(1,max(0,u))
    return v*v*(3-2*v)

@lru_cache(3)
def plate(name):
    return cairo.ImageSurface.create_from_png(str(ART/(name+'.png')))

def landscape(d,realm,w,h,pan,zoom=1):
    if realm in ('hunt','bird','homecoming','deep'):
        src=plate(realm)
        x,y,W,H=0,0,src.get_width(),src.get_height()
    else:
        idx=ATLAS.index(realm)
        src=plate('realms' if idx<4 else 'skies')
        W,H=src.get_width()/2,src.get_height()/2
        x,y=W*(idx%2)+3,H*((idx//2)%2)+3
        W,H=W-6,H-6
    k=max(w/W,h/H)*zoom
    with d.at((w-W*k)*pan-x*k,(h-H*k)*.48-y*k,k):
        d.c.set_source_surface(src)
        d.c.get_source().set_filter(cairo.FILTER_BILINEAR)
        d.c.paint()

def veil(d,w,h,alpha=0):
    c=d.c
    pat=cairo.LinearGradient(0,0,0,h)
    for at,a in [(0,.38),(.2,.015),(.56,alpha),(.76,.25+alpha),(.96,.88),(1,.96)]:
        pat.add_color_stop_rgba(at,.024,.027,.078,min(1,a))
    c.set_source(pat)
    c.paint()
    pat=cairo.RadialGradient(w*.5,h*.47,h*.16,w*.5,h*.47,max(w,h)*.61)
    pat.add_color_stop_rgba(0,0,.02,.06,0)
    pat.add_color_stop_rgba(1,.03,.015,.08,.49)
    c.set_source(pat)
    c.paint()

def atmosphere(d,realm,t,w,h):
    warm=realm in ('war','hall','mountain','night')
    for i in range(32):
        x=(i*337+t*(32+i%7*12))%(w+64)-32
        y=(i*239+t*(-35 if warm else 54)+33*sin(i+t))%(h+34)-17
        r=1.5+.88*sin(3*t+i)
        if not warm and i%4==0:
            with d.at(x,y,.6+i%5*.24,t*2+i):
                d.path('#ec9970' if realm in ('river','garden') else '#b7ab4a',
                       (-9,0),(-1,-5,5,-5,11,0),(4,2,-4,6,-9,0))
        else:
            d.oval(x,y,r,r,(1,.78,.31,.85))
            d.oval(x,y,3*r,3*r,(1,.59,.07,.095))
    if realm in ('forest','lake','river'):
        for i in range(15):
            x=(i*133+t*18)%w
            y=h*(.63+.018*(i%5))
            if realm!='forest':
                d.stroke((1,.95,.75,.22),1.6,(x,y),(x+20+11*sin(i+3*t),y))
        for side in [0,1]:
            with d.at(side*w,h,1,flip=bool(side)):
                for i in range(20):
                    X=i*12
                    Y=-h*(.09+.31*abs(cos(i*41)))*(1-i/25)
                    d.path((.015,.087,.084,.76),(X,0),(X-21,Y*.7,X+11,Y,X+25+10*sin(t+i),Y),
                           (X+6,Y*.65,X+14,Y*.3,X+14,0))

def stage(d,q,t,u,level,voice,w,h):
    wide=w>h
    cx=w/2
    base=h*(.805 if wide else .762)
    scale=(1.28 if wide else 1.93)
    a,cast,realm=q.action,q.people,q.realm
    move=smooth(u)
    z=1.055+.06*move
    pan=.5+.24*sin(q.index*2.4+.7)+.16*(move-.5)
    if a in ('close','curse','medium','aim','hook','reveal'):z+=.19
    if a=='travel':pan=.35+.32*move
    scene=Scene(d,q,t,u,level,voice,w,h)
    pan=.5+.31*scene.bias+.13*(move-.5)*scene.depth
    z+=.074*(1+scene.depth)
    landscape(d,realm,w,h,pan,z)
    def person(name,x,ground=base,k=scale,flip=False,pose='rest',v=u,walk=0,mood=q.mood):
        warrior(d,name,x,ground,k,flip,t,v,pose,level if voice==name else 0,mood,walk)
    def close(name,x,flip=False,pose='rest',v=u,k=None,mood=q.mood):
        k=k or (3.45 if wide else 5.6)
        person(name,x,h*.39+310*k,k,flip,pose,v,mood=mood)
    def boy(who,x,y,k,flip=False,walking=0):
        asleep=q.number==33 and (a in ('bound','sink') or (q.index==6 and u<.35))
        warrior(d,who,x,y,k,flip,t,u,'rest',level if voice==who else 0,
                'asleep' if asleep else q.mood,walking,True)
    if realm=='deep':
        for i in range(43):
            x=(i*157+12*sin(t*3+i))%w
            y=(i*217-112*t)%h
            r=2+i%8
            d.oval(x,y,r,r,(.2,.85,1,.11),(.8,1,1,.57),.9)
    if q.arc:
        scene.perform()
    elif a in ('cradle','twoCradles'):
        if a=='twoCradles':
            for j,col in enumerate(['#158588','#b44c65']):
                cradle(d,w*(.27+.46*j),h*(.4+j*.13),1.25,t+j,col)
        else:
            cradle(d,w*(.32+.36*u) if realm=='river' else cx,h*.50,1.92,t,'#962841')
    elif a=='snake':
        serpent(d,cx+w*scene.bias*(.26-.29*move),h*(.61-.11*move),scale*(1.24+.29*scene.depth+.26*move),t,q.index==5)
    elif a=='picnic':
        boy('duryodhana',w*.29,base,scale*.85)
        boy('bhima',w*.71,base,scale*.95,True)
        table=h*.61
        for sign in [-1,1]:
            d.stroke('#563126',16,(cx+sign*80,table),(cx+sign*83,base))
        d.stroke('#794622',19,(cx-124,table+9),(cx+124,table+9))
        with d.at(cx,table,1.3):
            for j in range(5):d.oval(-52+26*j,-13-21*(j%2),15,15,'#ffb425','#b46419',2)
            d.oval(0,0,83,9,GOLD,LIGHT,2)
    elif a in ('bound','sink','swarm','breakFree'):
        y=base+(h*(u-.79) if a=='sink' else sin(t*3)*12)
        k=scale*.9
        boy('bhima',cx,y,k)
        with d.at(cx,y,k):
            for j in range(5):
                for side in [-1,1]:
                    delta=side*270*move if a=='breakFree' else 0
                    d.stroke('#574119',7,(delta,-161-j*14),(delta+side*68,-151-j*15))
                    d.stroke(GOLD,2,(delta,-162-j*14),(delta+side*68,-152-j*15))
        for side in [-1,1]:
            if a in ('swarm','breakFree'):
                space=.18+.13*cos(t*4) if a=='swarm' else .19+.53*move
                serpent(d,cx+w*side*space,h*.59,scale*.59,t+side,side<0)
    elif a=='bowl':
        with d.at(cx,h*.48,2.15):
            d.path(gold(-99,102),(-104,0),(-79,112,79,112,104,0),line=INK,w=3)
            d.oval(0,0,104,23,'#2cf0c0',LIGHT,4)
            for j in range(22):d.oval(j*7-74,-((j*19+t*79)%115),2,3,LIGHT)
    elif a=='return':
        person('kunti',w*.30,pose='open')
        boy('bhima',w*(.9-.32*u),base,scale*.85,True,1)
    elif a in ('homecoming','memory','gather','four'):
        if a=='memory':
            person('madri',w*.79,base-60,scale*.83,True,'open')
            person('kunti',w*.19,base-55,scale*.84,False,'open')
        else:person('kunti',cx,base-24,scale,False,'open' if q.index else 'heart',walk=move if q.index==10 else 0)
        brothers=['yudhishthira','nakula','arjuna','sahadeva','bhima']
        if a=="four":brothers.remove("bhima")
        for i,n in enumerate(brothers):
            k=scale*[.64,.48,.57,.47,.66][i]
            x=cx+(i-2)*w*(.18 if wide else .193)
            if a=='homecoming':
                x=cx+(x-cx)*(.85+.11*move if q.index else 1.32-.27*move)
                k*=.75+.26*move if q.index else 1.02
            if a=='gather':x=cx+(x-cx)*(1.56-.85*move)
            if a=='memory':x=(w+180)*((i*.2+t*.25)%1)-90
            y=base+17+28*(i%2)
            boy(n,x,y,k,i>=3 and a!='memory',1 if a in ('memory','homecoming') else 1-move if a=='gather' else 0)
    elif a=='spring':
        for j,n in enumerate(cast):
            person(n,w*(.02+.47*u+.36*j),base-j*17,scale*.92,False,walk=.95)
    elif a=='embrace':
        for j,n in enumerate(cast):
            person(n,cx+(2*j-1)*scale*(106-68*move),base+100,scale*1.28,bool(j),'hold')
    elif a=='loss':
        close('madri',cx,False,'heart',k=3.36 if wide else 5.2)
        with d.at(cx+w*.25,h*(.02+1.12*u*u),1.54,3*u):
            diadem(d,'crown',GOLD)
    elif a=='arms':
        person('kunti',cx,base+160,scale*1.36,False,'open')
    elif a=='twins':
        for i,n in enumerate(cast):
            boy(n,w*(.31+.38*i),base,scale*.97,bool(i))
    elif a=='overtake':
        # Separate lanes, then a short passing burst rather than a long occlusion.
        burst=smooth((u-.12)/.36)
        boy('duryodhana',w*(.32+.18*u),base-h*.17,scale*.62,False,.89)
        warrior(d,'bhima',w*(.075+.29*u+.484*burst),base,scale*.82,False,t,burst,
                'rest',0,'focus',1.13,True,bend=.14*(1-burst),nod=-.12*burst)
    elif a=='race':
        for i,n in enumerate(cast):
            x=w*(.02+.73*u+i*.26)
            boy(n,x,base-i*52,scale*(.92-.13*i),False,1.15)
    elif a=='tree':
        with d.at(cx,base,scale*.61,.043*sin(t*19)):
            d.path('#663720',(-61,0),(-6,-185,-6,-349,-123,-487),(-24,-420),
                   (0,-477),(7,-423),(206,-477),(181,-432),(5,-368),(17,-111),(52,0),line='#361b22',w=3)
            for i in range(8):d.oval(18*i-7,-456+(i%3)*11,52,31,'#294f35')
        boy('bhima',cx-scale*62,base,scale*.76,False,.36)
        boy('duryodhana',cx+scale*91,base-233*scale*(1-smooth((u-.27)/.6)),scale*.55,True,.9)
    elif a=='rise':
        boy('duryodhana',cx,base+(1-move)*h*.33,scale*1.08,True)
    elif a=='children':
        for j,n in enumerate(cast):
            x=cx+(j-(len(cast)-1)*.5)*w*.43+w*scene.bias*(.17-.24*move)
            warrior(d,n,x,base,scale*(.84+.12*scene.depth),bool(j),t,scene.beat,
                    'lift' if q.number==33 else 'reach' if q.index==0 else 'guard' if j else 'offer',
                    level if voice==n else 0,q.mood,.61*sin(pi*u),True)
    elif a=='childClose':
        k=3.37 if wide else 4.98
        k*=.96+.15*scene.depth*move
        warrior(d,cast[0],cx+scene.bias*w*.12,.405*h+310*k,k,scene.bias>0,t,move,
                'grief' if q.mood=='fear' else 'guard' if q.mood=='rage' else 'speak',
                level if voice==cast[0] else 0,q.mood,child=True,nod=.22*scene.depth*move)
    elif a in ('bird','birdWide','strike'):
        if a=='strike' and u<.39:
            close('arjuna',w*.22,False,'release' if u>.27 else 'aim',
                  max(0,(u-.27)*5) if u>.27 else 1,k=2.75 if wide else 2.55)
        else:
            k=(2.85 if wide else 3.55) if a=='bird' else 1.64
            if a=='bird' and q.index==6:k*=.66+.67*move
            x=cx+(85 if a=='bird' and not q.index else -72+107*move if a=='bird' else 0)
            y=h*.4
            f=(u-.39)/.61
            target(d,x,y,k,t,max(0,f-.29)*1.66 if a=='strike' else 0)
            if a=='strike' and 0<f<.44:
                with d.at(x,y,k):
                    arrow(d,-230+1600*(f-.29),-40,177)
    elif a=='hook':
        if u<.45:
            k=(4.35 if wide else 6.15)
            close('pandu',w*.29,False,'aim',.58+.42*smooth(u/.45),k)
        elif u<.69:
            stag(d,cx-72,base,2 if wide else 2.7,t,alert=smooth((u-.45)/.14))
        else:
            close('pandu',cx-38,False,'aim',1,6 if wide else 8)
    elif a in ('aim','archery','release'):
        hero=cast[0]
        if a=='release' and u>.145:
            if u<.44:
                f=(u-.145)/.295
                with d.at(-w*.1+w*1.13*f,h*.41,3.8,.09):
                    for i in range(6):
                        d.stroke((1,.84,.4,.42),.9,(-440,6*i-16),(-100-14*i,6*i-16))
                    arrow(d,-174,0,180)
            else:
                stag(d,w*(.27+1.12*(u-.44)),base,1.6 if wide else 2.1,t,True,False)
                stag(d,w*(.61+.82*(u-.44)),base+25,1.88 if wide else 2.46,t,True)
        else:
            release=a=='release' or (a=='archery' and u>.78)
            f=(u if a=='release' else u-.78)*4 if release else smooth(u*1.3)
            k=(2.32 if wide else 2.56)+.12*move
            if a=='aim' and wide:k*=1.18
            close(hero,w*(.34 if wide else .245),False,'release' if release else 'aim',f,k)
            if release and f>.045 and f<.48:
                with d.at(w*(.34 if wide else .245),h*.39,k):
                    arrow(d,16+900*(f-.045),36,160)
    elif a=='stags':
        stag(d,w*.30,base-h*.054,1.17 if wide else 1.35,t,False,False,.24+.04*sin(t*3),True)
        stag(d,w*.63,base,1.75 if wide else 1.68,t,alert=smooth((u-.19)/.29))
        if u>.64:
            with d.at(0,0):
                landscape(d,realm,w,h,.36,1.33)
                stag(d,cx-w*.27,h*.41+173*3.7,3.7,t,alert=1)
    elif a=='reveal':
        if u<.35:
            close('pandu',w*.45,False,mood='fear')
        else:
            k=scale*1.28
            person('hermit',w*.56,base+24,k,True,'heart')
            for i in range(10):
                theta=i*2*pi/10+t*.5
                r=100+230*(u-.35)
                d.oval(w*.56+r*cos(theta),base-235*k+r*sin(theta),3,3,LIGHT)
            d.color((1,.88,.46,max(0,.89-6*(u-.35))))
            d.c.paint()
    elif a=='curse':
        if u<.63:close('hermit',w*.62,True,'warn',u/.63,2.95 if wide else 4.22)
        else:close('pandu',w*.43,False,'heart',k=4.6 if wide else 6.7,mood='fear')
    elif a=='wedding':
        if u<.53:
            person('pandu',w*.29,k=scale*1.13,pose='heart')
            person('kunti',w*.71,k=scale*1.11,flip=True,pose='heart')
        else:
            close('madri',cx,True,'heart',k=(2.92 if wide else 4.8))
    elif a=='apart':
        person('pandu',w*(.4-.12*move),flip=True,pose='heart')
        person('kunti',w*.72,flip=True,pose='speak')
    elif a=='abdicate':
        if u<.47:
            person('pandu',w*(.35-.68*move),flip=True,walk=1)
        else:
            person('dhritarashtra',w*.5,k=scale*1.08,pose='heart')
    elif a=='travel':
        # The road passes behind the carriage. Independently sprung platform and axle.
        k=1.04 if wide else 1.34
        x=w*((.22+.22*move) if wide else (-.19+.70*move))
        for i,name in enumerate(cast):
            person(name,x+(i-(len(cast)-1)/2)*100*k,base-77*k+sin(t*11)*2,k*.92)
        chariot(d,x,base,k,t)
        horse(d,x+280*k,base,k*1.08,t)
        for i in range(18):
            r=(t*1.8+i*.13)%1
            d.oval(x+k*(231-i*15-r*74),base-12-48*r,7+23*r,5+12*r,(.91,.64,.32,.22*(1-r)))
    elif a=='track':
        left=q.index%2==1
        x=w*(.75-.45*u if left else .22+.48*u)
        person(cast[0],x,flip=left,walk=1)
    elif a=='dice':dice(d,cx,h*.45,1.64,move)
    elif a=='wheel':wheel(d,cx,h*.44,2.7 if wide else 3.4,t*2.6)
    elif a=='lotus':lotus(d,cx,h*.58,1.83 if wide else 2.15,move)
    elif a=='crown':
        with d.at(cx,h*.57,(4.9 if wide else 7)+.36*move):
            diadem(d,'crown',GOLD)
    elif a=='boat':
        x=w*((.22+.22*move) if wide else (-.19+.70*move))
        lift=sin(t*3)*4
        for i,n in enumerate(cast[:2]):person(n,x+(-90 if not i else 90),base-26+lift,scale*.72,bool(i))
        with d.at(x,base+lift,1.25):
            d.path('#743720',(-245,-89),(-198,-6,177,-9,228,-102),(190,5),(103,30,-132,26,-196,-3),line=GOLD,w=5)
            d.stroke('#e1a559',7,(-85,16),(2,-209))
    elif a=='vista':
        if cast:person(cast[0],w*(.29+.12*u),base-13,scale*.62,walk=1)
        if realm in ('war','mountain','river'):
            for j in range(8):
                x=(u*.57+j*.11)*w
                y=h*(.19+.08*cos(7*j+t))
                b=9*sin(6*t+j)
                d.stroke(INK,2,(x-13,y-b),(x,y),(x+13,y-b))
    elif a=='duel' and len(cast)>1:
        for side,n in enumerate(cast[:2]):
            x=w*(.5+(-1 if side==0 else 1)*(.27-.085*sin(pi*u)))
            person(n,x,flip=bool(side),pose='warn',mood='rage')
            with d.at(x,base-210*scale,scale,r=(-.8+1.1*move)*(1 if not side else -1),flip=bool(side)):
                d.stroke(GOLD,6,(59,0),(155,-73))
                d.oval(156,-74,20,21,gold(134,180),INK,2)
    elif len(cast)>=2 and a in ('pair','speak'):
        for i,n in enumerate(cast):
            x=cx+w*(i-(len(cast)-1)/2)*(.30 if len(cast)==3 else .43)
            person(n,x,base-15*(i%2),scale*(.88 if len(cast)==3 else 1.07),x>cx,'speak' if voice==n or (voice=='narrator' and i==0) else 'rest')
    elif cast:
        f=cast.index(voice) if voice in cast else 0
        close(cast[f],w*(.56 if q.index%2 else .44),bool(q.index%2),
              'speak' if voice==cast[f] else 'heart' if q.mood=='grief' else 'rest',
              k=(3.72 if wide else 5.65) if a=='close' else (2.14 if wide else 3.57))
    atmosphere(d,realm,t,w,h)
    veil(d,w,h)

@lru_cache(256)
def captions(line,wide):
    face=font(36 if wide else 42,True)
    rows=['']
    for word in line.split():
        test=(rows[-1]+' '+word).strip()
        if face.getlength(test)>(1100 if wide else 596):rows.append(word)
        else:rows[-1]=test
    if len(rows)>1 and len(rows[-1].split())==1:
        old=rows[-2].split()
        if len(old)>1 and face.getlength(old[-1]+' '+rows[-1])<596:
            rows[-1]=old.pop()+' '+rows[-1]
            rows[-2]=' '.join(old)
    return face,rows

def canvas(w,h):
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h)
    return surf,Pen(cairo.Context(surf))

def image(surf):
    return Image.frombytes('RGB',(surf.get_width(),surf.get_height()),surf.get_data(),'raw','BGRX')

def render(shot,beat,u,t,level,wide):
    w,h=(1280,720) if wide else (720,1280)
    surf,d=canvas(w,h)
    stage(d,shot,t,u,level,beat[1],w,h)
    im=image(surf)
    draw=ImageDraw.Draw(im)
    face,rows=captions(beat[3],wide)
    if len(rows)>3 and not wide:
        chunks=[rows[j:j+2] for j in range(0,len(rows),2)]
        words=sum(len(s.split()) for s in rows)
        pos=u*words
        for block in chunks:
            pos-=sum(len(s.split()) for s in block)
            if pos<0:break
        rows=block
    y=h*(.876 if wide else .807)
    for i,row in enumerate(rows):
        draw.text((w/2,y+(i-(len(rows)-1)/2)*face.size*1.19),row,font=face,anchor='mm',
                  fill='#fff1cb' if beat[1]=='narrator' else '#ffffff',stroke_width=3,stroke_fill='#180f1c')
    return im

def titles(size,title,count,fps,shot,closing=False):
    w,h=size
    wide=w>h
    lines,face=fit('Malli Kaluddaam' if closing else title,w-130,130 if wide else 210)
    for k in range(count):
        u=k/max(1,count-1)
        surf,d=canvas(w,h)
        realm=shot.realm if closing else {25:'hunt',39:'bird',31:'homecoming'}.get(shot.number,shot.realm)
        b=sin(shot.number*2.4)
        p=smooth(u)
        landscape(d,realm,w,h,.42 if realm=='hunt' else .5+.26*b,1.056+.04*p+.042*b)
        if realm not in ('hunt','bird','homecoming') and shot.people:
            j=len(shot.people)-1 if closing else 0
            scale=(2.64 if wide else 4.05)*(.97+.13*b+.13*(1-p if closing else p))
            pose='pray' if closing else 'guard' if realm=='war' else 'offer' if realm=='river' else 'open'
            warrior(d,shot.people[j],w*(.5+b*(.155-.087*p)),h*.326+310*scale,scale,
                    b>0,k/fps,p,pose,0,'quiet' if closing else shot.mood,
                    child=j in shot.children or shot.action in ('race','snake','children'),nod=(.19 if closing else -.14)*p)
        atmosphere(d,realm,k/fps,w,h)
        veil(d,w,h,.23)
        im=image(surf)
        draw=ImageDraw.Draw(im)
        color='#ffda84'
        center=.72*h
        draw.text((w/2,h*.094),'S T O R Y   P O T',anchor='mm',font=font(21 if wide else 24),fill=color,stroke_width=2,stroke_fill=INK)
        sub='THANK YOU  •  SUBSCRIBE' if closing else 'MAHABHARATAM'+(f'    /    {shot.number:02}' if shot.number else '')
        draw.text((w/2,center-face.size*len(lines)*.61-28),sub,anchor='mm',font=font(21 if wide else 24),fill=color,stroke_width=2,stroke_fill=INK)
        for j,row in enumerate(lines):
            draw.text((w/2,center+(j-(len(lines)-1)/2)*face.size*1.12),row,anchor='mm',font=face,
                      fill='#fff1c9',stroke_width=3,stroke_fill=INK)
        y=center+face.size*len(lines)*.61+30
        span=smooth(u*3)*w*.21
        draw.line((w/2-span,y,w/2+span,y),fill=color,width=2)
        yield im.tobytes()
