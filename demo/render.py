"""Run with Python, Pillow, DejaVu Sans and ffmpeg. Uses fictional data."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import csv,subprocess,math
from functools import lru_cache
root=Path(__file__).parent
with (root/'standings.csv').open() as source:
    head,*rows=csv.reader(source)
points=[list(map(int,row[1:])) for row in rows]
palette=['#ADF878','#BDA4FF','#62DCF5','#FFAB7D','#FF89B1']
@lru_cache(None)
def font(size):
    return ImageFont.truetype('DejaVuSans-Bold.ttf',size)
with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-movflags','+faststart',str(root/'standings.mp4')],stdin=subprocess.PIPE) as proc:
    for frame in range(360):
        im=Image.new('RGB',(720,1280),'#10131C')
        d=ImageDraw.Draw(im)
        def label(x,y,s,size,color='#F6F4EF',anchor='lt'):
            d.text((x,y),s,font=font(size),fill=color,anchor=anchor)
        label(54,84,'NIGHT CIRCUIT   /   TEAM POINTS',23,palette[0])
        label(50,153,'Who takes',76)
        label(50,237,'the lead?',76)
        t=max(0,min(5,(frame-24)/60))
        k=int(t)
        u=(1-math.cos(math.pi*min(1,(t-k)*1.55)))/2
        a,b=points[k],points[min(k+1,5)]
        label(54,360,'ROUND  %02d  /  06'%(k+1+(u>.5)),25)
        for i in range(6):
            x=365+51*i
            d.rounded_rectangle((x,366,x+39,376),5,palette[0] if i<=t+.36 else '#353949')
        for i,name in enumerate(head[1:]):
            val=a[i]*(1-u)+b[i]*u
            y=437+126*i
            d.rounded_rectangle((42,y-9,678,y+89),12,'#1D2130')
            label(60,y+6,name,31,palette[i])
            label(657,y+6,str(round(val)),31,anchor='rt')
            d.rounded_rectangle((60,y+56,60+int(val*5.4),y+73),8,palette[i])
        label(54,1105,'NOVA WINS BY 4 POINTS' if frame>=309 else 'FICTIONAL LEAGUE',26,palette[1])
        label(54,1165,'SELF-SERVE LAB    /    SAMPLE DATA',19,'#AAB3C9')
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError('Video encoding failed')
