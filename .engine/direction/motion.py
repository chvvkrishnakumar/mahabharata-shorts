"""Two-plane blocking for dialogue, physical interactions, transport and combat."""
from math import sin, cos, pi
from performers import warrior, arrow, diadem, GOLD, LIGHT, INK, GARNET, gold
from props import horse, chariot, wheel, dice, lotus, serpent, stag, cradle
from direction import sheet, SHARED


def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)


class Scene:
    def __init__(self,d,q,t,u,level,voice,w,h):
        self.d,self.q,self.w,self.h=d,q,w,h
        self.t,self.u,self.move=t,u,ease(u)
        self.level,self.voice=level,voice
        self.cx,self.base,self.wide=w/2,h*.76,w>h
        self.k=1.27 if self.wide else 1.88
        self.action,self.n,self.index,self.cast=q.action,q.number,q.index,q.people
        # Stagger hand accents, depth and leading foot so a cut never restarts
        # the previous gesture. Direction follows the line of action in pairs.
        self.phase=q.number*2.39996+q.index*3.745
        self.bias=sin(self.phase)
        self.depth=cos(self.phase*1.57)
        self.beat=ease((u-.04-.08*(1+self.depth))/(.59+.21*self.bias))

    def actor(self,i,x,y=None,size=1,flip=None,pose='rest',walk=0,v=None,mood=None,tilt=0,bend=0,nod=0):
        idx=i if isinstance(i,int) else self.cast.index(i) if i in self.cast else -1
        name=self.cast[i] if isinstance(i,int) else i
        child=idx in self.q.children or name.startswith('young')
        name=name.removeprefix('young')
        scale=size*self.k*(.76 if child else 1)
        if flip is None:flip=x>.5
        if v is None:v=self.move
        if y is None:y=self.base/self.h
        with self.d.at(x*self.w,y*self.h-149*scale,scale,tilt):
            warrior(self.d,name,0,149,1,flip,self.t,v,pose,self.level if self.voice==name else 0,
                    mood or self.q.mood,walk,child,bend,nod)

    def perform(self):
        if self.action not in SHARED:
            sheet(self.q.arc)[0].play(self)
        elif self.action in ('ride','sail','horse','deer','wheel','bird','dice','lotus','snake','cradle','crown'):
            self.insert()
        elif self.action in ('enter','exit','stride','cross','chase','circle','charge','retreat','approach'):
            self.travel()
        elif self.action in ('draw','aim','shoot','slash','clash','strike','drawSword','shield','dodge','fall'):
            self.combat()
        else:
            self.dialogue()

    def insert(self):
        d,w,h,k,t,a=self.d,self.w,self.h,self.k,self.t,self.action
        p=self.beat
        b=self.bias
        x=w*(.48+.12*b+(self.move-.5)*.22*self.depth)
        y=h*(.48+.08*self.depth)
        if a in ('ride','horse','sail'):
            cart=a=='ride'
            ox=w*((.02 if cart else .23)+self.move*(.49+.16*b))
            k*=.77 if self.wide else .59 if cart else .74
            floor=self.base-21*sin(self.u*pi)
            for i in reversed(range(len(self.cast))):
                dx=(i-(len(self.cast)-1)*.5)*109*k
                self.actor(i,(ox+dx)/w,(floor-k*(58 if cart else 61)+3*sin(8*t+i))/h,
                           k/self.k*.84,False,'hold' if not i else 'speak')
            if cart:
                chariot(d,ox,floor,k,t)
                horse(d,ox+277*k,floor,k,t)
            elif a=='horse':
                horse(d,ox,floor,k*1.16,t)
            else:
                with d.at(ox,floor,k,.026*sin(3*t)):
                    d.path('#793520',(-247,-109),(-148,-43,145,-46,226,-106),(138,0),(-135,0),line=GOLD,w=5)
                    d.stroke(GOLD,5,(-153,-38),(0,-19,122,-31,151,-43))
                    with d.at(41,-203,1,.56*sin(3*t)):
                        d.stroke('#612b1a',12,(0,-20),(0,225))
                        d.oval(0,229,21,44,gold(-21,21))
            return
        if a=='deer':
            self.actor(0,.12+.27*self.move,.68,.73,False,'rest',.77)
            stag(d,w*(.51+.46*self.u),self.base,k*.85,t,running=self.u>.55)
            return
        if a=='bird':
            for i in range(4):
                f=self.u+.1*i
                with d.at(w*(-.31+.99*f),h*(.19+.24*abs(sin(2*f+b))+.071*i),k*(1.21-i*.21)):
                    for side in [-1,1]:
                        wing=side*54
                        lift=48*sin(7*t+i)
                        d.path(INK,(0,0),(.5*wing,-27,wing,lift,wing,lift-13),(.7*wing,lift+18),(0,12))
                    d.oval(0,0,14,7,INK)
            return
        self.actor(0,.28+.44*(b>0),.66,.7+.06*b,b>0,
                   'lift' if a=='crown' else 'offer' if a in ('cradle','lotus') else 'reach',v=p)
        if len(self.cast)>1:
            self.actor(1,.74-.48*(b>0),.67,.63,b<0,'guard',v=1-p)
        with d.at(x,h*.61+.05*y,k*(.93+.18*self.depth),.08*b*(1-self.move)):
            if a=='wheel':wheel(d,72*(p-.5),-41,1.41,t+p*4)
            elif a=='dice':dice(d,0,-21,.89,p)
            elif a=='lotus':lotus(d,0,32-39*p,.92+p*.19,p)
            elif a=='snake':serpent(d,48-80*p,-47,1,t,b>0)
            elif a=='cradle':cradle(d,47*b*(p-.5),-28-38*p,1,t,'#ad2340')
            elif a=='crown':
                with d.at(0,-101+103*p,2.09,.27*(1-p)*b):diadem(d,'crown',GOLD)

    def travel(self):
        a,p,b,u=self.action,self.move,self.bias,self.u
        count=len(self.cast)
        left=b<0
        def side(x):return 1-x if left else x
        fast=a in ('charge','chase')
        for j in reversed(range(count)):
            v=ease((u-.065*j)/(.86+.09*self.depth))
            z=.72+.10*b-.06*j
            y=.76-.041*j
            walk=(1.12 if fast else .85)*(.53+.47*sin(pi*v))
            flip=left
            tilt=(.15 if fast else .036)*(-1 if left else 1)*sin(pi*v)
            pose='drawSword' if a=='charge' else 'rest'
            if a in ('approach','retreat') and (j or count>1):
                x=.76-(j-1)*.175 if j else .09+(.37-.04*count+.085*b)*(v if a=='approach' else 1-v)
                if j:walk=0;flip=not left;pose='guard' if a=='retreat' else 'speak'
            elif a=='circle':
                angle=pi*(u+j*2/count)+.34*b
                x=.5+.32*cos(angle)
                z+=.15*sin(angle)
                y=.68+.11*sin(angle)
                flip=(x>.5)!=left
            elif a=='cross':
                x=.08+.83*u if j==0 else .92-.79*u+.16*(j-1)
                if j:flip=not left
            elif a=='chase':
                x=.08+.67*u+.235*j
                y-=.065*sin(pi*v)
            elif a=='exit':
                x=.32+.59*v-.18*j
                z-=.24*v
                y-=.14*v
            elif a=='retreat':
                x=.58-.34*v
                z-=.2*v
            elif a=='stride':
                x=.08+(.47-.08*(count-1))*u+.196*j
                y+=.085*(u-.5)
                z+=.31*u
            else:
                x=.02+(.62-.095*(count-1)+.06*b)*v+.224*j if count<4 else .014+.29*v+.193*j
                z+=.18*v
            self.actor(j,side(x),y,z,flip,pose,walk,v,tilt=tilt,nod=.09*sin(v*pi))

    def combat(self):
        a,p,b,u=self.action,self.beat,self.bias,self.u
        ranged=a in ('draw','aim','shoot')
        left=b<0
        def side(x):return 1-x if left else x
        k=.87+.09*self.depth
        floor=.77
        wind=ease(u/.34)
        impact=ease((u-.32)/(.27+.12*self.depth))
        recoil=ease((u-.6)/.32)
        for j in range(1,len(self.cast)):
            pose='strike' if a in ('fall','shield','dodge','clash') else 'guard'
            self.actor(j,side(.72+.14*(j-1)-.07*impact+.09*recoil),floor-j*.044,k-.08*j,
                       not left,pose,walk=.6*sin(pi*u),v=impact,tilt=(-1 if left else 1)*.17*recoil)
        x=.24+.055*self.depth
        if ranged:
            size=(1.33 if a=='aim' and len(self.cast)==1 else k)
            height=floor+(size-k)*.53
            shot=(u-.53-.11*b)*4
            release=a=='shoot' and shot>0
            v=shot if release else .56+.44*p if a=='aim' else wind if a=='shoot' else p
            self.actor(0,side(x),height,size,left,'release' if release else 'aim',v=v,nod=-.05*p)
            if a=='shoot' and .045<shot<1:
                with self.d.at(side(x)*self.w,height*self.h,self.k*size*(.76 if 0 in self.q.children else 1),flip=left):
                    arrow(self.d,20+1050*(shot-.045),-271+68*shot*shot,161)
            return
        sign=-1 if left else 1
        if a=='fall':
            f=ease((u-.16)/.68)
            self.actor(0,side(.4-.124*f),.74-.08*f,k,left,'grief',v=wind,tilt=-1.46*sign*f,bend=.69*f)
        elif a=='dodge':
            self.actor(0,side(.45-.22*p),floor,k,left,'guard',v=p,bend=sin(pi*p),tilt=-sign*.43*sin(pi*p))
        else:
            pose='strike' if a in ('strike','clash','slash') else a
            v=impact if pose=='strike' else p
            self.actor(0,side(x+.13*impact-.045*wind),floor,k,left,pose,.8*sin(pi*p),v,
                       tilt=sign*((.35 if a=='slash' else .19)*v-.1*wind-.08*recoil))
            if a=='clash' and .4<impact and recoil<1:
                with self.d.at(self.cx,self.h*.39,self.k):
                    for i in range(13):
                        r=pi*i*2/13
                        f=(impact+recoil)*38
                        self.d.stroke(LIGHT,3,(cos(r)*f,sin(r)*f),(cos(r)*f*1.48,sin(r)*f*1.48))

    def dialogue(self):
        a,p,u,b=self.action,self.beat,self.u,self.bias
        count=len(self.cast)
        solo=count==1
        left=b<0
        sign=-1 if left else 1
        def side(x):return 1-x if left else x
        accent=sin(pi*p)
        late=ease((u-.54)/.45)
        lean=nod=bend=walk=0
        flip=left
        v=p
        contact=a in ('embrace','whisper','take','pull','push','bless','offer','catch')
        intimate=a in ('listen','whisper','grieve','answer','mourn','vow','recoil','turn','refuse')
        k=(1.67 if intimate else .94)+.19*self.depth if solo else (1.18 if intimate and count==2 else .94)-.11*(count-2)+.065*self.depth
        y=.76+max(0,k-1)*(.57 if self.wide else .48)
        x=.47+.095*b if solo else .241+.042*self.depth-.022*(count-2)
        pose={'salute':'pray','bow':'pray','pray':'pray','reach':'reach','offer':'offer','take':'pull',
              'point':'point','warn':'point','refuse':'push','plead':'offer','recoil':'guard',
              'grieve':'grief','turn':'speak','listen':'heart','answer':'speak','whisper':'reach',
              'argue':'push','command':'point','vow':'lift','reveal':'open','hide':'guard',
              'embrace':'offer','guard':'guard','mourn':'grief','lift':'lift','lower':'lift',
              'pull':'pull','push':'push','throw':'strike','catch':'pull','summon':'open',
              'bless':'point','vanish':'open','rally':'lift','rise':'reach','kneel':'pray'}[a]
        if a in ('kneel','rise'):
            bend=p if a=='kneel' else 1-p
            nod=.24*bend
            lean=.16*bend
        elif a in ('salute','pray','bow'):
            nod=(.4 if a=='bow' else .2)*sin(pi*u)
            lean=(.46 if a=='bow' else .11)*accent
            v=min(1,p*1.65)
        elif a in ('grieve','mourn','lower'):
            v=1-p if a=='lower' else p
            nod=.3*p
            lean=.18*p
            bend=.8*late if a=='mourn' else .19*late
        elif a in ('recoil','refuse','hide'):
            x+=.065-.12*p
            lean=-.22*p+.11*late
            nod=.13*sin(pi*u*3) if a=='refuse' else -.16*accent
            if a=='hide':bend=.54*p;flip=not left
        elif a in ('turn','listen','answer','whisper'):
            if a=='turn':
                flip=not left if p<.42 else left
                x+=.09*(p-.5)
                walk=.65*accent
            lean=(.22 if a=='whisper' else .097)*accent
            nod=.17*sin((1.5+.35*self.depth)*pi*u)*(.67 if a=='listen' else 1)
        elif a in ('offer','take','embrace','bless','reach','plead','push','pull'):
            approach=p if a not in ('take','pull') else 1-p
            x+=(.154 if a=='embrace' else .081)*approach
            walk=.48*accent
            lean=(.18 if a!='pull' else -.15)*accent
            if a=='plead':bend=.35*p;nod=-.14*p
        elif a in ('warn','point','argue','command','rally'):
            lean=.19*accent+.06*p
            x+=.052*p
            v=p*(1-.38*late) if a=='warn' else p-.24*sin(pi*late) if a=='argue' else p
            nod=-.15*accent
        elif a in ('vow','summon','reveal','lift'):
            nod=-.23*p
            lean=-.12*accent
            bend=.24*accent
            if a=='vow':pose='point';lean=-.18*p
        elif a=='vanish':
            y-=.25*p
            k*=1-.45*p
        elif a in ('throw','catch'):
            pose='push' if a=='throw' else 'pull'
            lean=.19*sin(pi*p)
        else:
            lean=.14*accent
            bend=.25*accent
        for j in reversed(range(1,count)):
            r=ease((u-.12*j)/(.61+.19*self.depth))
            xx=.75+.06*b if count==2 else .91-(count-1-j)*(.46/(count-2))
            if contact:xx-=r*(.187 if a=='embrace' else .081)
            if a in ('push','command','warn','argue'):xx+=.06*r
            response=('offer' if a=='embrace' else 'reach' if a in ('take','offer') else
                      'pray' if a=='bless' else 'guard' if a in ('argue','warn','push') else
                      'speak' if self.cast[j]==self.voice else 'heart' if self.q.mood=='grief' else 'rest')
            self.actor(j,side(xx),y-.027*j,k*(.93-.043*(j-1)),not left,response,
                       .39*sin(pi*r) if contact else 0,r,tilt=-sign*.08*sin(pi*r),nod=.165*sin(pi*r),
                       bend=.35*r if a=='bless' else 0)
        if a=='vanish':self.d.c.push_group()
        self.actor(0,side(x),y,k,flip,pose,walk,v,tilt=lean*sign,bend=bend,nod=nod)
        if a=='vanish':
            self.d.c.pop_group_to_source()
            self.d.c.paint_with_alpha(1-p)
        if a in ('throw','catch'):
            f=p if a=='throw' else 1-p
            with self.d.at(self.w*side(x+.16+.66*f),self.h*(.45-.21*sin(pi*f)),self.k,f*7):
                self.d.oval(0,0,17,17,gold(-17,17),INK,2)
                self.d.gem(0,0,1.2,GARNET)
