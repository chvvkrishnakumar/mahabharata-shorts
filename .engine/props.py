"""Animals, transport and cutaways with their own motion."""
from math import pi, sin, cos
from performers import INK, LIGHT, GOLD, GARNET, gold, grad

def stag(d,x,y,s,t,running=False,antlers=True,alert=1,flip=False):
    stride=sin(t*11) if running else 0
    jump=max(0,cos(t*11))*38 if running else 0
    brown='#9b4827'
    dark='#582529'
    with d.at(x,y,s,flip=flip):
        d.oval(0,-1,90,9,(.07,.03,.02,.24))
        with d.at(0,-jump):
            for side in [-1,1]:
                for front in [-1,1]:
                    a=front*52
                    k=a+front*stride*31+side*7
                    end=k+stride*28+side*17
                    rise=(1+sin(t*11+side*1.7))*14 if running else 0
                    col=brown if side==1 else '#733325'
                    d.path(col,(a-12,-101),(a+15,-101),(k+5,-53),(end+3,-6-rise),
                           (end-3,-6-rise),(k-5,-53),line=dark,w=1.5)
                    d.path(dark,(end-4,-10-rise),(end+9,-1-rise),(end-4,-1-rise))
            d.path('#fce7b1',(-61,-107),(-78,-105,-91,-126,-90,-138),(-76,-122,-60,-129,-61,-107),line=dark)
            d.path(grad(0,-125,0,-67,'#823625','#cf7437','#ffebb5'),(-68,-95),
                   (-84,-155,9,-102,55,-133),(78,-94,66,-74,40,-69),
                   (24,-62,-16,-85,-41,-68),(-66,-56,-70,-85,-68,-95),line=dark,w=2)
            for i in range(18):
                d.oval(-56+(i*23)%95,-112+(i*11)%22,2.9,2.1,'#ffe9b7')
            angle=(1-alert)*1.38+(.04*sin(t*11) if running else .025*sin(t*4))
            with d.at(51,-105,1,angle):
                d.path(grad(-2,-20,49,-20,'#b4552c','#f4b369','#ffebbd'),(-24,-13),(3,-33,7,-75,25,-80),
                       (46,-64),(19,-41,30,23,-8,34),line=dark,w=1.2)
                with d.at(26,-69,1,-angle*.28):
                    if antlers:
                        for m in [0,13]:
                            d.stroke(dark,4.5,(m,-8),(m-44,-39,m-33,-51,m-22,-79))
                            d.stroke(dark,3,(m-27,-43),(m-49,-53),(m-57,-72))
                            d.stroke(dark,3,(m-22,-34),(m-14,-45),(m-12,-60))
                    d.path(brown,(0,-6),(-25,0,-30,-12,-35,-27),(-14,-24,0,-15,0,-6),line=dark)
                    d.path('#ebad68',(0,-6),(-17,-10),(-26,-20))
                    d.path('#d88141',(-9,-3),(0,-27,22,-21,29,-4),(49,10),(46,20,29,21,15,14),(-3,14),line=dark,w=1.5)
                    d.path('#ffe5b2',(0,11),(29,10),(44,15),(26,27,7,12,0,11))
                    d.oval(45,10,6,4,INK)
                    d.oval(15,-2,7,5.5,INK)
                    d.oval(17,-3,1.8,1.7,'#fffbe2')

def wheel(d,x,y,s,t):
    with d.at(x,y,s,-t):
        for i in range(12):
            with d.at(r=i*pi/6):
                d.stroke('#562337',7,(0,0),(0,-76))
                d.stroke(GOLD,3,(0,0),(0,-76))
        for radius,col,width in [(78,INK,13),(78,'#ac5022',9),(75,LIGHT,2),(80,GOLD,2)]:
            d.oval(0,0,radius,radius,None,col,width)
        d.oval(0,0,15,15,gold(-12,12),INK,2)
        d.gem(0,0,1.15)

def chariot(d,x,y,s,t):
    with d.at(x,y,s):
        d.stroke(INK,9,(-98,-62),(-98,-310))
        d.stroke(GOLD,5,(-98,-62),(-98,-310))
        flap=sin(6*t)*13
        d.path(GARNET,(-98,-303),(-140,-313,-157,-275,-236,-290+flap),
               (-179,-263+flap),(-199,-242+flap),(-162,-238,-121,-276,-98,-257),line=GOLD,w=2)
        d.stroke('#6d2b17',14,(-138,-82),(254,-82))
        d.path(gold(-152,153),(-131,-77),(-152,-177),(-108,-137,15,-98,100,-136),
               (149,-203),(156,-156,145,-97,118,-78),line=INK,w=4)
        d.path('#7d2031',(-118,-90),(-129,-141),(13,-90,104,-115,132,-146),(110,-90))
        for j in range(7):d.gem(-93+32*j,-103,.93,'#119a99')
        wheel(d,-64,-65,.82,-3*t)
        wheel(d,85,-65,.82,-3*t)

def lotus(d,x,y,s,u):
    with d.at(x,y,s):
        for j in [-3,3,-2,2,-1,1,0]:
            with d.at(r=j*(.27+.15*u)):
                d.path(grad(0,-130,0,0,'#fff3bc','#fd7f83','#9f1e56'),
                       (0,0),(-71,-44,-17,-96,0,-133),(15,-105,73,-32,0,0),line='#ffa787',w=2)

def dice(d,x,y,s,u):
    for i,num in enumerate((5,2)):
        with d.at(x+(-1 if i else 1)*(80+60*u),y-60*abs(sin(3*pi*u))*(1-u)+i*25,s,(1-u)**2*7+i*.29):
            d.path('#8f552f',(-54,-55),(48,-55),(70,-32),(70,71),(-33,71),(-54,53),line=INK,w=3)
            d.path(grad(-40,-50,50,40,'#ffffd4','#ebb874'),(-54,-55),(54,-55),(54,55),(-54,55),line='#ad5819',w=3)
            for px,py in [(-26,-26),(26,26),(26,-26),(-26,26),(0,0)][:num]:
                d.oval(px,py,8,8,'#571b20')

def horse(d,x,y,s,t):
    # Two diagonal leg pairs move in opposition. The near pair covers the tack.
    with d.at(x,y,s):
        d.oval(0,-1,133,10,(.04,.02,.05,.24))
        phase=t*8.8
        rise=-5*abs(sin(phase))
        for depth in (-1,1):
            for front in (-1,1):
                a=depth*front*sin(phase)
                b=max(0,cos(phase)*depth*front)
                hip=(front*69,-132+rise)
                knee=(front*57+a*34,-64-23*b)
                foot=(front*72+a*48,-10-b*44)
                for col,width in [(INK,16),('#ac8765' if depth<0 else '#ffe6ba',12)]:
                    d.stroke(col,width,hip,knee,foot)
                d.stroke('#493041',13,foot,(foot[0]+6,foot[1]+6))
            if depth==-1:
                d.path('#503035',(-84,-144),(-163,-144,-112,-93,-184,-70+17*sin(phase)),
                       (-122,-63,-130,-105,-89,-110))
                d.path(grad(0,-170,0,-82,'#fffbe6','#efdbb4','#af744e'),
                       (-89,-91),(-126,-204,-6,-135,44,-159),(56,-216,111,-230,126,-199),
                       (93,-189,114,-153,91,-104),(65,-63,35,-104,-35,-86),
                       (-54,-70,-77,-78,-89,-91),line=INK,w=2)
                d.path('#573440',(119,-200),(76,-246,53,-176,14,-179),(20,-155),(56,-149),(81,-196))
                with d.at(107,-196+rise,1,.06*sin(phase)):
                    d.path('#fff0c9',(-18,7),(-19,-27),(-5,-14),(17,-16),(51,24),(46,36),
                           (23,29),(8,21),(-19,20),line=INK,w=2)
                    d.oval(12,0,4,4,INK)
                    d.oval(43,24,4,3,INK)
                    d.stroke(GARNET,5,(2,-13),(-7,22),(28,27),(41,11))
                    d.stroke(GOLD,3,(-6,19),(-136,39))
                    d.gem(-5,6,.76)
                d.path('#962337',(-57,-153),(10,-153),(22,-98),(-28,-80),(-62,-103),line=GOLD,w=4)
                d.gem(-24,-119,2.2,'#118986')

def target(d,x,y,s,t,drop=0):
    with d.at(x,y,s):
        d.path('#442534',(-260,113),(-114,45,36,111,250,31),(80,109,-117,71,-260,161),line='#181524',w=3)
        d.stroke('#ab6734',5,(-234,109),(-144,73,-22,93,159,57))
        for i in range(8):
            with d.at(-225+i*58,100-i*4,.9,.7*sin(i*17)+.08*sin(t)):
                if abs(i-4)>1:
                    d.path('#29644d',(0,0),(-40,-38,-31,-57,-6,-74),(20,-50,32,-24,0,0),line='#71a455')
        for j in (-15,15):d.stroke(GOLD,6,(j,34),(j,73),(j-13,74))
        d.path('#116682',(17,12),(163,38),(162,53),(42,43),(135,68),(22,45),line=INK,w=2)
        d.oval(0,10,62,45,grad(0,-35,0,55,'#edae27','#ffcf70','#a64315'),INK,2)
        for i in range(4):
            d.path(['#193564','#0d647e','#229c9a','#4fc2aa'][i],
                   (-18,-16),(16,-55,64,10,108-12*i,33-11*i),(29,33-i*6,-22,29-i*5,-18,-16),line=GOLD,w=1.6)
        with d.at(-41,-36+610*drop*drop,1,-4.3*drop):
            for j in range(3):
                d.stroke(GOLD,4,(4,-17),(4+j*10,-65+j*4))
                d.oval(4+j*10,-65+j*4,4,5,LIGHT)
            d.oval(0,0,34,35,grad(-31,0,29,0,'#35b4bd','#0d556e'),GOLD,3)
            d.path(GOLD,(-32,-5),(-64,7),(-31,10),line=INK,w=2)
            d.oval(-12,-4,12,12,GOLD,INK,2)
            d.oval(-12,-4,8,8,GARNET)
            d.oval(-15,-7,3,3,LIGHT)

def serpent(d,x,y,k,t,flip=False):
    with d.at(x,y,k,flip=flip):
        body=grad(-32,-47,62,95,'#9bcc5e','#117567','#112a49')
        pts=[(-106,78),(-10,55,87,99,24,35),(-18,4,23,-25,0,-59)]
        d.stroke(INK,26,*pts)
        d.stroke(body,23,*pts)
        d.stroke('#e1c657',4,*pts)
        with d.at(0,-63,1,.19*sin(t*3)):
            d.path(body,(-13,32),(-83,-61,80,-58,15,35),(5,51),line=INK,w=3)
            d.oval(-2,0,29,18,'#257f67',GOLD,2)
            d.oval(-15,-3,7,6,LIGHT)
            d.oval(-16,-3,1.7,5,INK)
            d.stroke('#b92035',2,(-28,7),(-43,11+sin(t*12)*4))
            d.gem(3,-23,.78)

def cradle(d,x,y,k,t,cloth):
    with d.at(x,y,k,.07*sin(t*3)):
        d.oval(0,25,120,35,'#60311c',GOLD,3)
        d.oval(17,-2,69,30,cloth,LIGHT,3)
        d.oval(-48,-22,34,36,'#c37749',INK,2)
        d.path(INK,(-82,-22),(-91,-70,-12,-78,-13,-30),(-25,-38,-31,-43,-47,-41),
               (-59,-36,-76,-29,-82,-22))
        for m in [-57,-29]:
            d.stroke(INK,2.4,(m-7,-23),(m-5,-18,m+5,-19,m+7,-23))
        d.stroke('#812e30',2,(-49,-8),(-42,-5),(-37,-7))
        d.path(grad(0,20,0,89,'#e4a240','#673121'),(-120,17),(0,48,66,29,120,17),
               (95,108,-95,108,-120,17),line=GOLD,w=4)
        for j in range(3):d.stroke('#823e1f',3,(-105+j*12,35+j*15),(0,59+j*12,82,35+j*14,106-j*12,35+j*15))
