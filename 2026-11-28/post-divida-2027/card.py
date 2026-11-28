from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import glob, os
os.chdir('/workspace/agro-texto/2026-11-28-divida')
def font(cands,size):
    for c in cands:
        g=glob.glob(c,recursive=True)
        if g: return ImageFont.truetype(g[0],size)
    return ImageFont.load_default()
BOLD=["/usr/share/fonts/**/Montserrat-ExtraBold.ttf","/usr/share/fonts/**/Montserrat-Bold.ttf","/usr/share/fonts/**/DejaVuSans-Bold.ttf"]
REG=["/usr/share/fonts/**/Montserrat-SemiBold.ttf","/usr/share/fonts/**/DejaVuSans.ttf"]
W,H=1080,1350
im=Image.open('bg.jpg').convert('RGB')
s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
x0=(im.width-W)//2
# bias a bit toward the field (lower) so green remains visible under lower boxes
y0=(im.height-H)//2 + 80
y0=max(0, min(y0, im.height-H))
im=im.crop((x0,y0,x0+W,y0+H))
im=ImageEnhance.Brightness(im).enhance(0.78)
d=ImageDraw.Draw(im)
def box(lines,f,y,pad=26,fill=(200,16,30)):
    widths=[d.textlength(l,font=f) for l in lines]; lh=f.size+14
    bw=max(widths)+2*pad; bh=lh*len(lines)+2*pad-14
    bx=(W-bw)//2; d.rectangle([bx,y,bx+bw,y+bh],fill=fill)
    for i,l in enumerate(lines): d.text(((W-widths[i])//2,y+pad+i*lh),l,font=f,fill='white')
    return y+bh
f0=font(BOLD,46); f1=font(BOLD,56); f2=font(BOLD,36); f3=font(REG,30); f4=font(REG,22)
y=box(["A DÍVIDA DO AGRO"],f0,50,fill=(20,20,20))
y=box(["QUASE 1 EM CADA 4 REAIS","DO CRÉDITO JÁ ESTÁ","NO VERMELHO"],f1,y+20)
y=box(["Carteira problemática: R$ 205,46 bi","23,8% de R$ 864,24 bi"],f2,y+36)
y=box(["Banco Central, ago/2026  |  Serasa/Forbes, 27/10"],f4,y+10,pad=12,fill=(20,20,20))
y=box(["E 2027 pode apertar ainda mais"],f2,y+16)
box(["Comente  |  Agro em Campo"],f3,y+18,pad=14,fill=(20,20,20))
c="Foto: Marcelo Camargo/Agência Brasil, CC BY 3.0 BR (Wikimedia)"
d.text((W-d.textlength(c,font=f4)-16,H-32),c,font=f4,fill=(240,240,240))
im.save('card.jpg',quality=90)
print(im.size)
