"""Series title overlay, end preview and two soft original bell notes."""
import os
from functools import lru_cache
from math import pi, sin, exp
from PIL import Image, ImageDraw, ImageFont

TAIL=44
INK=(7,22,34)
GOLD='#ffd480'

@lru_cache(None)
def font(size,serif=False):
    return ImageFont.truetype(os.getenv('SERIES_SERIF','Georgia Bold.ttf') if serif else os.getenv('SERIES_SANS','Arial Bold.ttf'),size)

def title(draw,text,y,size):
    while size>22 and font(size,True).getlength(text)>610:
        size-=1
    draw.text((360,y),text,fill='#fff1d4',font=font(size,True),anchor='mm')

def decorate(image,index,k,total,number,current,following,pair_end=None):
    if index==0:
        card=Image.new('RGBA',image.size)
        d=ImageDraw.Draw(card)
        for y in range(217):
            d.line((0,y,720,y),fill=INK+(int(247*min(1,(217-y)/64)),))
        label = f'{number:02d}–{pair_end:02d}' if pair_end else f'{number:02d}'
        d.text((360,71),f'M A H A B H A R A T A    /    {label}',font=font(23),fill=GOLD,anchor='mm')
        title(d,current,125,40)
        reach=round(170*min(1,k/12))
        d.line((360-reach,170,360+reach,170),fill=GOLD,width=2)
        image.paste(card,(0,0),card)
    if index==-1 and k>=total-TAIL:
        since=k-(total-TAIL)
        alpha=min(1,since/7)
        panel=image.copy()
        panel.paste(INK,(0,870,720,1280))
        d=ImageDraw.Draw(panel)
        d.polygon([(360,874),(370,884),(360,894),(350,884)],fill=GOLD)
        for x in [223,387]:
            d.line((x,884,x+110,884),GOLD,width=2)
        d.text((360,959),f'NEXT   /   EPISODE {number+1:02d}' if following else 'M A H A B H A R A T A',
               font=font(28),fill=GOLD,anchor='mm')
        title(d,following or 'To be continued',1035,51)
        image=Image.blend(image,panel,alpha)
        if total-k<=6:
            image=Image.blend(image,Image.new('RGB',image.size,INK),1-(total-k-1)/6)
    return image

def ring(pcm,rate,spf):
    for start,hz in [(0,587.33),(len(pcm)-TAIL*spf,440),(len(pcm)-TAIL*spf+rate//4,659.25)]:
        for k in range(min(int(rate*1.45),len(pcm)-start)):
            t=k/rate
            a=2*pi*t*hz
            env=min(1,t*90,(1.45-t)*10)*exp(-3.6*t)
            pcm[start+k]+=int(580*env*(sin(a)+.24*sin(a*2.01)+.09*sin(a*3.98)))
