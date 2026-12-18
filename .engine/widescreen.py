"""16:9 camera and titles. Keep the foreground artwork at its original aspect ratio."""
from functools import lru_cache
from math import sin
from PIL import Image,ImageDraw
from lake_art import g,o,p,lotus,N,G,C
from bookends import TAIL,INK,font

def scenery(warm,place):
    if place in ('throne','court'):
        from epic import hall
        return ''.join(g(x,0,1,hall(0)) for x in [-720,720])
    sky='url(#dawn)' if warm else 'url(#dusk)'
    a=p('M-440 0H1160V900H-440Z',sky)
    sunx=360 if place in ('stars','boat','sunrise','lake','pair') else 702
    a+=o(sunx,345,163,'#ffda89' if warm else '#b6dfcc')+o(sunx,345,179,'none',C,1)
    a+=p('M-440 301 Q-228 195 80 419 T590 435 Q941 197 1160 322 V900 H-440Z','#a45b4c' if warm else '#427678')
    for x,y,s in [(-183,507,.98),(-95,513,.63),(796,482,.65),(890,476,1.13),(982,460,.56)]:
        a+=g(x,y,s,p('M-44 0V-41H-33L-40 -50H-28L-33 -61H-22L-26 -73H-16L0 -104L16 -73H26L22 -61H33L28 -50H40L33 -41H44V0Z','#58374a' if warm else '#234e5d')+o(0,-110,5,G))
    a+=p('M-440 434 Q-98 518 217 516 T1160 414 V630H-440Z','#153947')
    a+=p('M-440 535H1160V900H-440Z','url(#water)')
    for j in range(55):
        a+=p(f'M{(j*137)%1500-434} {545+j*4} h{26+j%9*7}','none','#448989',2)
    if place in ('battlefield','duel','arrows'):
        a+=p('M-440 620H1160V920H-440Z','#723439')
    if place=='forest':
        for x in (-316,-164,-52,765,895,1054):
            a+=g(x,693,1,p('M-20 0L-6 -530H21L33 0Z',N)+o(0,-506,112,'#16433f'))
    for x,flip in [(-440,False),(1160,True)]:
        tree=p('M0 0H200Q61 102 121 247Q210 423 94 598L241 615H0Z',N)
        tree+=p('M32 314 Q136 53 452 73 Q169 113 89 366Z',N)
        for j in range(8):
            tree+=o(56*j,28+35*sin(j*1.2),90-j*4,N)
            tree+=p(f'M{125+36*j} 61 q-24 77 0 {102+44*sin(j)}','none',N,4)
        a+=g(x,0,1,tree,0,flip)
    return a


def compose(art,shot,t):
    place=shot.partition(':')[0]
    if place in ('throne','court'):
        return art
    if place=='stars':
        for j in range(70):
            x=(j*219)%1570-430
            if x<0 or x>720:
                art+=o(x,132+(j*73)%343,1.8+sin(t*6+j),C)
    if place=='boat':
        art=g(135*(2*t-1),-58,1,art)
    elif place in ('palace','destiny'):
        art=g(-54,-58,1.15,art)
    for x,y in [(-344,692),(-180,736),(885,732),(1046,677)]:
        art+=lotus(x,y+5*sin(t*6+x),1.05,.7)
    return art


@lru_cache(None)
def shade():
    card=Image.new('RGBA',(1280,720))
    pen=ImageDraw.Draw(card)
    for y in range(485,720):
        pen.line((0,y,1280,y),fill=INK+(int(253*min(1,(y-485)/111)),))
    return card


@lru_cache(256)
def wrap(text,maxsize=44):
    words=text.split()
    for size in range(maxsize,17,-1):
        f=font(size,True)
        if f.getlength(text)<1110:
            return f,[text]
        choices=[(' '.join(words[:j]),' '.join(words[j:])) for j in range(1,len(words))]
        if choices:
            rows=min(choices,key=lambda pair:max(f.getlength(x) for x in pair))
            if max(f.getlength(x) for x in rows)<1110:
                return f,rows
    raise ValueError('Split a long caption into shorter lines.')


def caption(im,text):
    im.paste(shade(),(0,0),shade())
    pen=ImageDraw.Draw(im)
    face,rows=wrap(text)
    for j,line in enumerate(rows):
        pen.text((640,623+(j-(len(rows)-1)/2)*face.size*1.22),line,font=face,
                 anchor='mm',fill='#fff3d9' if len(rows)>1 else G)
    return im


def decorate(im,index,k,total,number,current,following):
    if index==0:
        card=Image.new('RGBA',im.size)
        pen=ImageDraw.Draw(card)
        for y in range(134):
            pen.line((0,y,1280,y),fill=INK+(int(240*min(1,(134-y)/60)),))
        pen.text((640,35),f'M A H A B H A R A T A    /    {number:02d}',font=font(18),fill=G,anchor='mm')
        face,rows=wrap(current,34)
        for j,row in enumerate(rows):
            pen.text((640,76+j*36),row,font=face,anchor='mm',fill='#fff3d9')
        im.paste(card,(0,0),card)
    if index==-1 and k>=total-TAIL:
        panel=im.copy()
        panel.paste(INK,(0,555,1280,720))
        pen=ImageDraw.Draw(panel)
        pen.text((640,587),f'NEXT   /   EPISODE {number+1:02d}' if following else 'M A H A B H A R A T A',font=font(21),fill=G,anchor='mm')
        face,rows=wrap(following or 'To be continued',40)
        for j,row in enumerate(rows):
            pen.text((640,637+j*42),row,font=face,anchor='mm',fill='#fff3d9')
        im=Image.blend(im,panel,min(1,(k-total+TAIL)/7))
        if total-k<=6:
            im=Image.blend(im,Image.new('RGB',im.size,INK),1-(total-k-1)/6)
    return im
