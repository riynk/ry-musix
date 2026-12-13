from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, shutil

ROOT=Path.cwd()
TMP=Path("/tmp/rymusix-final-media-fix"); TMP.mkdir(parents=True,exist_ok=True)
SOURCE=TMP/"reference.webp"
with SOURCE.open("wb") as f:
    subprocess.run(["git","cat-file","blob","8329a08d441859a4d2a9f9f00bf62f03e93b16e8"],stdout=f,check=True)
sketch=Image.open(SOURCE).convert("RGB")
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(n,b=True):
    try:return ImageFont.truetype(BOLD if b else REG,max(8,int(n)))
    except:return ImageFont.load_default()
def tile(n):return sketch.resize((n,n),Image.Resampling.LANCZOS)
outputs={}
def load(p):
    q=ROOT/p
    return Image.open(q).convert("RGB") if q.exists() else None
def reg(p,im):
    out=TMP/p;out.parent.mkdir(parents=True,exist_ok=True)
    if out.suffix.lower()==".webp":im.save(out,"WEBP",quality=92,method=6)
    elif out.suffix.lower() in (".jpg",".jpeg"):im.save(out,"JPEG",quality=94,optimize=True)
    else:im.save(out,"PNG",optimize=True)
    outputs[p]=out
def patch_header(p,box,xy,size,textxy,fs,label,fill=(0,0,0),color=(250,246,238)):
    im=load(p)
    if im is None:return
    d=ImageDraw.Draw(im);d.rectangle(box,fill=fill)
    im.paste(tile(size),xy)
    ImageDraw.Draw(im).text(textxy,label,font=font(fs),fill=color)
    reg(p,im)

# Fix the share card's phone preview using the already-corrected Home screenshot.
home_out=outputs.get("docs/assets/home.png")
home_preview=Image.open(home_out).convert("RGB") if home_out and home_out.exists() else load("docs/assets/home.png")
card=Image.new("RGB",(1200,630),(13,12,12)); px=card.load()
for x in range(1200):
    t=x/1199; c=(int(18+35*t),int(13+8*t),int(10+5*t))
    for y in range(630):px[x,y]=c
d=ImageDraw.Draw(card);d.rectangle((0,0,12,630),fill=(255,111,20))
mask=Image.new("L",(210,210),0);ImageDraw.Draw(mask).rounded_rectangle((0,0,209,209),radius=36,fill=255)
card.paste(tile(210),(65,168),mask)
d=ImageDraw.Draw(card)
d.text((320,170),"RYMUSIX",font=font(78),fill=(255,255,255))
d.text((325,277),"Your music. Your way.",font=font(34),fill=(255,178,95))
d.text((325,343),"An independent, open-source music player.",font=font(22,False),fill=(220,213,205))
d.text((325,410),"Android  •  Open source  •  No ads",font=font(22),fill=(255,173,63))
if home_preview:
    ph=home_preview.resize((265,574),Image.Resampling.LANCZOS)
    pm=Image.new("L",ph.size,0);ImageDraw.Draw(pm).rounded_rectangle((0,0,264,573),radius=22,fill=255)
    card.paste(ph,(875,28),pm);ImageDraw.Draw(card).rounded_rectangle((871,24,1144,606),radius=26,outline=(125,118,109),width=4)
for p in ["docs/assets/share-card.png","docs/assets/share-card.webp"]:reg(p,card)

# Fix the actual Blaze Together app-bar position in the collage (the first edit was too high).
patch_header("docs/assets/screens/screens-2.png",(253,101,406,130),(257,104),20,(281,106),13,"Rym Together",fill=(0,0,0))
# Also replace the small Blazify wordmark inside the miniature phone preview in the center panel.
patch_header("docs/assets/screens/screens-2.png",(680,186,755,204),(681,188),13,(697,190),8,"Rymusix",fill=(0,0,0))

# Fix subtitle cleanly so no pixels of the previous Blazify caption remain.
p="fastlane/metadata/android/en-US/images/phoneScreenshots/07.png"
im=load(p)
if im:
    w,h=im.size
    d=ImageDraw.Draw(im)
    d.rectangle((int(.12*w),int(.145*h),int(.88*w),int(.205*h)),fill=(55,29,12))
    txt="Tap once and Rymusix names it."
    f=font(.036*w,False)
    box=d.textbbox((0,0),txt,font=f)
    tw=box[2]-box[0]
    d.text(((w-tw)//2,int(.158*h)),txt,font=f,fill=(220,205,190))
    reg(p,im)

# Wrapped release image: cover the old icon from its actual left edge.
patch_header("docs/assets/releases/9.21.0/3_wrapped.jpg",(143,306,354,340),(146,309),23,(174,311),10,"RYMUSIX Wrapped 2026",fill=(0,0,0))

# Rebuild the 9.21.0 Together promo text and embedded app identity in their actual positions.
p="docs/assets/releases/9.21.0/5_together.jpg"
im=load(p)
if im:
    d=ImageDraw.Draw(im)
    d.rectangle((145,72,400,178),fill=(56,29,12))
    d.text((231,82),"Rym",font=font(36),fill=(250,246,238))
    d.text((174,132),"Together",font=font(36),fill=(255,142,48))
    # App bar inside the phone.
    d.rectangle((110,315,280,348),fill=(0,0,0))
    im.paste(tile(24),(113,319))
    ImageDraw.Draw(im).text((143,321),"Rym Together",font=font(16),fill=(245,237,225))
    # Main feature title inside the app screen.
    d=ImageDraw.Draw(im);d.rectangle((178,439,371,482),fill=(0,0,0))
    d.text((190,447),"Rym Together",font=font(23),fill=(244,237,225))
    reg(p,im)

# Export corrected files identically to each Android source branch where those paths exist.
branches=["main","weblate-rymusix-app","release/9.17.0"]
subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
subprocess.run(["git","fetch","origin"],check=True)
for branch in branches:
    subprocess.run(["git","checkout","-B",branch,f"origin/{branch}"],check=True)
    changed=[]
    for rel,out in outputs.items():
        target=ROOT/rel
        if target.exists():
            shutil.copy2(out,target);changed.append(rel)
    if changed:
        subprocess.run(["git","add",*changed],check=True)
        if subprocess.run(["git","diff","--cached","--quiet"]).returncode!=0:
            subprocess.run(["git","commit","-m","Polish embedded Rymusix branding in composite images"],check=True)
            subprocess.run(["git","push","origin",f"HEAD:{branch}"],check=True)
    print(f"{branch}: polished {len(changed)} files")
# Clean up one-time tools from main.
subprocess.run(["git","checkout","-B","main","origin/main"],check=True)
for rel in [".github/scripts/finalize_embedded_media.py",".github/workflows/finalize-embedded-media.yml"]:
    if (ROOT/rel).exists():subprocess.run(["git","rm","-f","--",rel],check=True)
subprocess.run(["git","commit","-m","Remove one-time image polish tooling"],check=True)
subprocess.run(["git","push","origin","HEAD:main"],check=True)
print("Final media polish committed to Android branches.")
