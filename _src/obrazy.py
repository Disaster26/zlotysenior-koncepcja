# Przygotowanie obrazów do img/ (webp bez metadanych)
from PIL import Image
import os
S='_src/orig/'; O='img/'
def warianty(src, nazwa, szer, q=80, crop=None):
    im=Image.open(S+src).convert('RGB')
    if crop: im=im.crop(crop)
    for w in szer:
        if w>im.width: continue
        h=round(im.height*w/im.width)
        im.resize((w,h),Image.LANCZOS).save(f'{O}{nazwa}-{w}.webp','WEBP',quality=q,method=6)
        print(nazwa,w,h)
warianty('px_6975180.jpg','kuchnia',[640,1024,1600,2000,2560],q=78)
warianty('px_8439677.jpg','list',[640,1000,1400])
warianty('px_5591274.jpg','laptop',[640,1000,1400])
for f in os.listdir(S):
    if f.startswith('yt_') and not f.endswith('_sd.jpg'):
        im=Image.open(S+f)
        if im.width<1000: continue
        warianty(f,'odc-'+f[3:-4],[480,800])
# Oskar
warianty('oskar_src.jpg','oskar',[320,640],q=82)
# logo: biale tlo -> przezroczystosc
im=Image.open(S+'logo_src.jpg').convert('RGB')
px=im.load(); out=Image.new('RGBA',im.size)
op=out.load()
for y in range(im.height):
    for x in range(im.width):
        r,g,b=px[x,y]; m=min(r,g,b)
        a=255 if m<200 else max(0,int((255-m)/55*255))
        a=min(255,a)
        op[x,y]=(r,g,b,a)
bb=out.getbbox(); out=out.crop(bb)
for w in [96,192,320]:
    out.resize((w,w),Image.LANCZOS).save(f'{O}logo-{w}.webp','WEBP',quality=90,method=6)
    out.resize((w,w),Image.LANCZOS).save(f'{O}logo-{w}.png',optimize=True)
out.resize((180,180),Image.LANCZOS).save('apple-touch-icon.png')
out.resize((48,48),Image.LANCZOS).save('favicon-48.png')
