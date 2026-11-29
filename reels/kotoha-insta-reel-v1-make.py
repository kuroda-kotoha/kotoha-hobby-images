from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; BG=(250,244,232); NAVY=(30,45,90)
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
P='/home/claude/kotoha-hobby-images/posts/'
def font(s): return ImageFont.truetype(F,s,index=0)
def fit(img,maxw,maxh):
    r=min(maxw/img.width,maxh/img.height); return img.resize((int(img.width*r),int(img.height*r)),Image.LANCZOS)
def ctext(d,y,t,s,c=NAVY):
    f=font(s); w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=c)
def scene(name,src=None,top=None,bottom=None):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    if src:
        im=fit(Image.open(P+src).convert('RGB'),1000,1350)
        c.paste(im,((W-im.width)//2,(H-im.height)//2+40))
    if top: ctext(d,150,top,72)
    if bottom: ctext(d,1720,bottom,54,(90,90,90))
    c.save(name)
scene('s01.png','IMG-PROF-fullbody.png','ことはのホビーノート','インスタ、はじめました')
L=['IMG-CODE-asama-pair.png','IMG-CODE-ef63-1-pair.png','IMG-CODE-dd54.png','IMG-PENGIN.png','IMG-ASA-bedhead.png','IMG-ASA-kotatsu-c62.png']
for i,s in enumerate(L): scene(f's{i+2:02d}.png',s)
c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
ctext(d,700,'服は、機関車の色。',76); ctext(d,840,'絵とコーデは',60); ctext(d,930,'インスタで見られます',60)
ctext(d,1150,'@kotoha_hobby',80,(30,45,90))
c.save('s08.png')
