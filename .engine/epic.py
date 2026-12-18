"""Character styling and reusable shots for the English Mahabharata series."""
from math import sin, pi
from lake_art import p, g, o, halo, portrait, crown, hand, lotus, ease, G, N, H, C, R, T

# Base figure, robe, voice, and identifying feature.
CAST = {
 'devavrata':('nakula','#178b81',13,'crown'),
 'bhishma':('nakula','#178b81',13,''),
 'elder':('king','#e2d7b6',16,'silver'),
 'shantanu':('king','#992c32',15,'crown'),
 'fisherman':('king','#8a5334',16,'wrap'),
 'ganga':('madri','#33cbcd',9,''),
 'satyavati':('kunti','#713789',5,''),
 'chitrangada':('bhima','#973449',14,'crown'),
 'gandharva':('nakula','#3582a5',17,'wing'),
 'vichitravirya':('nakula','#4764ae',18,'crown'),
 'amba':('madri','#b13835',1,''),
 'ambika':('kunti','#367d78',7,''),
 'ambalika':('madri','#a54472',9,''),
 'salva':('bhima','#814528',14,'crown'),
 'vyasa':('king','#c7621f',16,'sage'),
 'attendant':('kunti','#567951',0,''),
 'dhritarashtra':('king','#783855',17,'closed'),
 'pandu':('nakula','#99312d',15,'pale'),
 'vidura':('king','#326b63',12,'wrap'),
 'gandhari':('madri','#6e3481',6,'veil'),
 'gandhari-open':('madri','#6e3481',6,''),
 'kunti':('kunti','#ad2935',5,''),
 'madri':('madri','#267d8b',9,''),
 'karna':('arjuna','#d89722',14,'sun'),
 'yudhishthira':('king','#ba422f',18,''),
 'bhima':('bhima','#b04630',16,''),
 'arjuna':('arjuna','#3662a1',13,''),
 'nakula':('nakula','#23857d',15,''),
 'sahadeva':('saha','#99436d',12,''),
 'duryodhana':('bhima','#542955',17,'crown'),
 'dushasana':('bhima','#68392e',14,''),
 'shakuni':('king','#334954',12,'wrap'),
 'drona':('king','#986133',16,'silver'),
 'ashwatthama':('bhima','#367365',14,'gem'),
 'ekalavya':('arjuna','#637038',13,''),
 'draupadi':('kunti','#931447',1,'gem'),
 'krishna':('nakula','#e99916',15,'peacock'),
 'subhadra':('madri','#db6431',7,''),
 'abhimanyu':('nakula','#3659a1',18,'gem'),
}
ALIASES={'bheeshma':'bhishma','santanu':'shantanu','satyavathi':'satyavati',
         'bheema':'bhima','arjun':'arjuna','krishn':'krishna','grandfather':'elder',
         'yudhisthira':'yudhishthira','dronacharya':'drona','old bhishma':'elder'}
PLACES=set('boat petals throne crown duel battlefield court sisters chariot arrows forest heart-prince blindfold dice wheel'.split())


def actor(name,t,volume,turn=0):
    base,robe,_,kind=CAST[name]
    closed=kind=='closed' or .44<t<.49 or (name=='ambika' and t>.57)
    angle=turn+4*sin(2*pi*t)-3
    a=portrait(base,angle,closed,volume)
    from lake_art import colors
    a=a.replace(colors[base],robe)
    jewel=''
    if kind in ('crown','pale','sun','closed','peacock'):
        jewel=crown()
    if kind=='pale':
        a=a.replace('#d8814d','#edaa78')
    if kind in ('silver','sage'):
        a=a.replace(H,'#e7decb' if kind=='silver' else '#65312a')
        jewel+=p('M-36 39 Q0 159 60 142 L73 68 Q16 103 -36 39','#e7decb' if kind=='silver' else '#65312a')
    if kind=='wrap':
        jewel+=p('M-128 -43 Q-128 -198 12 -132 Q80 -134 74 -72 Q-12 -89 -128 -43',robe,G,3)
        jewel+=p('M-116 -73 Q-29 -123 60 -92','none',G,3)
    if kind=='veil':
        jewel+=p('M-39 -26 L78 -30 78 4 -42 3Z','#381a36',G,2)
    if kind=='wing':
        jewel+=p('M-62 -72 Q-159 -99 -153 -189 L-89 -141 -88 -170Z',T,C,3)
    if kind=='gem':
        jewel+=o(35,-64,13,G)+o(35,-64,9,'#ac193a')
    if kind=='peacock':
        a=a.replace('#d8814d','#448ebe').replace('#813938','#254878')
        jewel+=p('M-27 -154 Q-123 -252 -66 -255 Q-12 -267 -27 -154','#298469',G,3)+o(-52,-220,23,G)+o(-52,-220,16,'#204397')
    if kind=='sun':
        jewel+=o(-43,48,17,G)+o(-43,48,9,R)
        a+=p('M-111 127 Q-38 263 105 152 L127 202 Q10 329 -110 268Z','url(#gold)',C,4)
    return a+g(0,0,1,jewel,angle)


def hall(t):
    a=p('M0 0H720V930H0Z','#4c2131')
    for x in (110,360,610):
        a+=g(x,676,1,p('M-96 0V-307Q-98 -396 0 -457Q98 -396 96 -307V0Z','url(#dawn)',G,4)+o(0,-215,57,'#ffe2a2'))
    for x in (0,225,495,720):
        a+=g(x,707,1,p('M-30 0V-591H30V0Z','#8d3436',G,3)+p('M-43 -500H43M-40 -45H40','none',G,14))
    a+=p('M0 672H720V935H0Z','#3b2131')+p('M0 699H720M0 746H720M0 810H720','none','#ba6952',5)
    return a


def epic(shot,t,voice,level,people=None):
    e=ease(t)
    a=''
    if shot in CAST or '+' in shot:
        names=shot.split('+')
        if len(names)==1:
            a+=halo(341,412,1.18,13*t)
            a+=g(320,429+6*sin(6*t),1.48,actor(shot,t,level if voice==shot else 0))
        else:
            for j,name in enumerate(names):
                talking=voice==name
                a+=g(160+400*j,426+23*j,1.18+.06*e*talking,actor(name,t,level if talking else 0,0 if talking else 7),0,j==1)
    elif shot in ('court','throne'):
        a=hall(t)
        if shot=='throne':
            a+=halo(360,395,1.02,8*t)
            a+=p('M215 769V393Q360 158 505 393V769Z','#831e32',G,18)
            a+=p('M191 606H529V746H191Z','#ba3c34',G,16)
            for x in (181,539):
                a+=p(f'M{x} 562V769','none',G,38)+o(x,541,41,'url(#gold)')
        else:
            for i,name in enumerate(['vidura','shantanu','bhishma']):
                a+=g(93+265*i,478-60*(i%2),1,actor(name,t,0),0,i==2)
    elif shot=='sisters':
        for i,name in enumerate(['amba','ambika','ambalika']):
            a+=g(128+i*230,441-53*(i%2),.98,actor(name,t,0),0,i==2)
    elif shot=='heart-prince':
        a+=g(314,392,1.67,actor('bhishma',t,level,7))+hand(365,692-70*e,1,-48,'#d8814d')
    elif shot=='blindfold':
        a+=g(341,393,1.68,actor('gandhari-open',t,0))
        a+=g(0,675-305*e,1,p('M0 -39 Q372 -13 720 -42 V34 Q371 65 0 36Z','#391731',G,5))
    elif shot=='boat':
        boat=p('M-238 -60 Q0 47 238 -60 Q204 79 0 62 Q-203 77 -238 -60Z','#702f27',G,6)
        boat+=p('M-158 -118 L74 113','none','#d7a663',11)
        boat+=p('M52 88 L119 123 107 151 69 129Z','#915433')
        x=239+245*t
        passengers=people or ['satyavati']
        riders=''.join(g((j-.5)*172 if len(passengers)==2 else -16,-129,.56,
                          actor(who,t,level if voice==who else 0).replace('900','306'),0,j==1)
                       for j,who in enumerate(passengers))
        a+=g(x,649+6*sin(9*t),1,riders+boat)
        for j in range(8):
            a+=p(f'M{x-205+j*19} {722+j*14}h{209-j*16}','none','#c7e0cc',3)
    elif shot=='petals':
        a+=g(353,535,1.26,actor('bhishma',t,0,-14))
        for j in range(53):
            a+=g((j*173+47*sin(t*5+j))%720,(j*93+t*641)%859,1,p('M0 0Q-26 -17 0 -34Q25 -17 0 0','#ffd8a3' if j%2 else '#f26667'),180*t+j*37)
    elif shot=='forest':
        for j in range(7):
            a+=g((j*179-87*t)%900-90,680,1,p('M-20 0L-6 -530H21L33 0Z',N)+o(0,-506,112,'#16433f'))
        who=people[0] if people else 'amba'
        a+=g(230+205*t,507+6*sin(16*t),1.1,actor(who,t,level if voice==who else 0))
    elif shot=='river':
        for j in range(16):
            x=(j*101+260*t)%840-120
            a+=p(f'M{x} {582+j*16} q42 -12 85 0 t85 0','none','#71bfbb',3)
        who=people[0]
        a+=g(203+65*t,444+4*sin(12*t),1.28,actor(who,t,level if voice==who else 0,14*e))
        a+=lotus(594-80*t,727+7*sin(7*t),1.2,e)
    elif shot=='dice':
        for j in range(2):
            a+=g(232+251*j,469-164*sin(pi*t),1,p('M-76 -76H76V76H-76Z',C,G,7)+''.join(o(x,y,12,R) for x,y in [(-41,-41),(41,41),(0,0)]+([(-41,41),(41,-41)] if j else [])),(j+1)*240*e)
    elif shot in ('wheel','chariot'):
        def wheel(x,y,s):
            return g(x,y,s,o(0,0,130,'none',G,15)+''.join(g(0,0,1,p('M0 0V-130','none',G,9),30*j) for j in range(12))+o(0,0,32,'url(#gold)'),390*t)
        if shot=='wheel':
            a+=wheel(360,443,1.85)
        else:
            x=132+341*t
            a+=g(x,489,.89,actor('bhishma',t,0).replace('900','249'))
            a+=g(x,651,1,p('M-158 -117 L120 -39 215 -173 157 44 -159 33Z','#9d3338',G,8)+p('M130 33H483','none',G,15))
            a+=wheel(x,695,.86)
    elif shot in ('duel','battlefield','arrows'):
        a+=p('M0 620Q336 533 720 619V920H0Z','#723439')
        for j in range(9):
            a+=g(77*j,695,1,p('M0 0V-265','none',N,6)+p(f'M0 -265 l{63+12*sin(9*t+j)} 25 -65 44Z',R))
        if shot=='duel':
            for j in range(2):
                a+=g(92+536*j,704,1,p('M-14 0L-16 -422 0 -477 16 -422 14 0Z','#e0e3d9',G,4)+p('M-61 -49H61','none',G,19),(-1)**j*(17+34*sin(pi*t)))
        if shot=='arrows':
            for j in range(11):
                a+=g((129*j+1080*t)%1100-260,191+43*j,1,p('M0 0H211','none',C,5)+p('M211 -13L248 0 211 13Z',G),8)
    elif shot=='crown':
        a+=halo(360,408,1.16,-24*t)+g(395,600+47*e,1.97,crown(),6-12*e)
    for j in range(13):
        a+=o((j*97+18*sin(j+t*6))%720,828-(j*271+t*155)%670,2.4,G)
    return a
