from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, shutil, os, math

ROOT = Path.cwd()
TMP = Path("/tmp/rymusix-rebrand-media")
TMP.mkdir(parents=True, exist_ok=True)
SOURCE = TMP / "reference_sketch.webp"
# The temporary upload was removed from the working tree after its blob was staged.
# Read the exact original uploaded WebP blob from Git history without re-encoding it.
with SOURCE.open("wb") as source_file:
    subprocess.run(["git", "cat-file", "blob", "8329a08d441859a4d2a9f9f00bf62f03e93b16e8"], stdout=source_file, check=True)
sketch = Image.open(SOURCE).convert("RGB")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(size, bold=True):
    path = FONT_BOLD if bold else FONT_REG
    try: return ImageFont.truetype(path, max(8, int(size)))
    except Exception: return ImageFont.load_default()

def sketch_tile(size):
    return sketch.resize((size, size), Image.Resampling.LANCZOS)

def save_like(im, out, fmt=None):
    out.parent.mkdir(parents=True, exist_ok=True)
    fmt = fmt or out.suffix.lstrip(".").upper()
    if fmt == "JPG": fmt = "JPEG"
    if fmt == "WEBP": im.save(out, "WEBP", quality=92, method=6)
    elif fmt == "JPEG": im.save(out, "JPEG", quality=94, optimize=True)
    else: im.save(out, "PNG", optimize=True)

outputs = {}
def load_image(path):
    p = ROOT / path
    if not p.exists(): return None
    return Image.open(p).convert("RGB")
def register(path, im):
    out = TMP / path
    save_like(im, out)
    outputs[path] = out
def patch_header(path, box, icon_xy, icon_size, text_xy, text_size, fill=(0,0,0), label="Rymusix", label_fill=(250,246,238)):
    im = load_image(path)
    if im is None: return
    d = ImageDraw.Draw(im)
    d.rectangle(box, fill=fill)
    im.paste(sketch_tile(icon_size), icon_xy)
    d = ImageDraw.Draw(im)
    d.text(text_xy, label, font=font(text_size, True), fill=label_fill, stroke_width=0)
    register(path, im)
def patch_icon(path, xy, size, bg=None, box=None):
    im = load_image(path)
    if im is None: return
    if box:
        ImageDraw.Draw(im).rectangle(box, fill=bg or (0,0,0))
    im.paste(sketch_tile(size), xy)
    register(path, im)

# 1) Rebuild Play Store feature graphic around the exact supplied sketch.
W,H = 1024,500
banner = Image.new("RGB",(W,H))
pix = banner.load()
for x in range(W):
    t=x/(W-1)
    c0=(255,139,0); c1=(235,24,18)
    c=tuple(int(c0[i]*(1-t)+c1[i]*t) for i in range(3))
    for y in range(H): pix[x,y]=c
d=ImageDraw.Draw(banner,"RGBA")
# Gentle audio spectrum and flowing lower waves.
for i in range(42):
    x=12+i*24
    height=70+int(105*(0.5+0.5*math.sin(i*0.72)))
    for j in range(0,height,10):
        d.rounded_rectangle((x,300-j,x+10,306-j),radius=3,fill=(255,224,150,65))
d.polygon([(0,392),(210,430),(420,416),(650,380),(840,340),(1024,292),(1024,500),(0,500)],fill=(160,0,0,75))
d.arc((-120,300,1070,650),190,350,fill=(255,188,60,210),width=3)
# Black rounded tile around original art; the drawing itself is untouched.
tile=sketch_tile(350)
mask=Image.new("L",(350,350),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,349,349),radius=62,fill=255)
banner.paste(tile,(55,73),mask)
d=ImageDraw.Draw(banner)
d.text((440,165),"Rymusix",font=font(82),fill=(255,255,255))
d.text((447,270),"Stream it. Feel it. Play it.",font=font(29,False),fill=(255,246,232))
d.rounded_rectangle((448,350,925,354),radius=2,fill=(255,219,172))
d.ellipse((655,326,702,373),fill=(255,255,255))
d.polygon([(674,338),(674,361),(691,349)],fill=(235,45,20))
register("fastlane/metadata/android/en-US/images/featureGraphic.png",banner)

# 2) Update composite Android screenshots where the old app mark/wordmark is embedded.
# Home screenshot used by the website (PNG and WebP are matching exports).
for p in ["docs/assets/home.png","docs/assets/home.webp"]:
    patch_header(p,(151,67,338,111),(157,73),32,(199,76),22,fill=(0,0,0))
# Welcome/onboarding artwork: small phone header inside the mock-up.
for p in ["docs/assets/welcome.png","docs/assets/welcome.webp"]:
    patch_header(p,(176,180,275,204),(180,184),15,(198,185),10,fill=(0,0,0))
# Play Store first screenshot: logo and wordmark in the phone's Home header.
p="fastlane/metadata/android/en-US/images/phoneScreenshots/01.png"
im=load_image(p)
if im:
    w,h=im.size
    sx=w/832; sy=h/1792
    box=(int(0.365*w),int(0.270*h),int(0.665*w),int(0.315*h))
    x,y=int(0.375*w),int(0.278*h); sz=max(24,int(0.055*w))
    ImageDraw.Draw(im).rectangle(box,fill=(0,0,0))
    im.paste(sketch_tile(sz),(x,y))
    ImageDraw.Draw(im).text((int(0.435*w),int(0.280*h)),"Rymusix",font=font(0.041*w),fill=(248,242,232))
    register(p,im)
# Play Store screenshot 07: rename the embedded feature caption, not the UI content.
p="fastlane/metadata/android/en-US/images/phoneScreenshots/07.png"
im=load_image(p)
if im:
    w,h=im.size
    ImageDraw.Draw(im).rectangle((int(.16*w),int(.158*h),int(.84*w),int(.198*h)),fill=(55,29,12))
    ImageDraw.Draw(im).text((int(.265*w),int(.164*h)),"Tap once and Rymusix names it.",font=font(.036*w,False),fill=(220,205,190))
    register(p,im)
# Website collages.
patch_header("docs/assets/screens/screens-1.png",(164,98,345,140),(168,106),29,(204,107),22,fill=(0,0,0))
patch_header("docs/assets/screens/screens-2.png",(255,65,411,104),(258,72),22,(282,76),13,fill=(0,0,0),label="Rym Together")
# Desktop screenshot: update the left app identity and window title only.
p="docs/assets/desktop/home.png"
im=load_image(p)
if im:
    ImageDraw.Draw(im).rectangle((5,34,115,62),fill=(12,35,39))
    im.paste(sketch_tile(17),(8,39))
    d=ImageDraw.Draw(im); d.text((29,40),"Rymusix",font=font(12),fill=(236,244,242))
    d.rectangle((446,14,515,31),fill=(10,15,16))
    d.text((471,16),"Rymusix",font=font(9),fill=(220,230,230))
    register(p,im)
p="docs/assets/desktop/home.webp"
im=load_image(p)
if im:
    ImageDraw.Draw(im).rectangle((5,34,115,62),fill=(12,35,39))
    im.paste(sketch_tile(17),(8,39))
    d=ImageDraw.Draw(im); d.text((29,40),"Rymusix",font=font(12),fill=(236,244,242))
    d.rectangle((446,14,515,31),fill=(10,15,16))
    d.text((471,16),"Rymusix",font=font(9),fill=(220,230,230))
    register(p,im)

# 3) Rebuild the share card as a new Rymusix composition, using the exact sketch.
home_preview = load_image("docs/assets/home.png")
card=Image.new("RGB",(1200,630),(13,12,12))
cp=card.load()
for x in range(1200):
    t=x/1199
    col=(int(18+35*t),int(13+8*t),int(10+5*t))
    for y in range(630): cp[x,y]=col
d=ImageDraw.Draw(card)
d.rectangle((0,0,12,630),fill=(255,111,20))
m=Image.new("L",(210,210),0); ImageDraw.Draw(m).rounded_rectangle((0,0,209,209),radius=36,fill=255)
card.paste(sketch_tile(210),(65,168),m)
d=ImageDraw.Draw(card)
d.text((320,170),"RYMUSIX",font=font(78),fill=(255,255,255))
d.text((325,277),"Your music. Your way.",font=font(34),fill=(255,178,95))
d.text((325,343),"An independent, open-source music player.",font=font(22,False),fill=(220,213,205))
d.text((325,410),"Android  •  Open source  •  No ads",font=font(22),fill=(255,173,63))
if home_preview:
    ph=home_preview.resize((265,574),Image.Resampling.LANCZOS)
    pm=Image.new("L",ph.size,0); ImageDraw.Draw(pm).rounded_rectangle((0,0,ph.width-1,ph.height-1),radius=22,fill=255)
    card.paste(ph,(875,28),pm)
    ImageDraw.Draw(card).rounded_rectangle((871,24,1144,606),radius=26,outline=(125,118,109),width=4)
register("docs/assets/share-card.png",card)
# Matching WEBP version.
register("docs/assets/share-card.webp",card)

# 4) New sketch icon in Android Auto What's New screenshot.
patch_icon("app/src/main/res/drawable-nodpi/whats_new_car_home.webp",(27,30),48,bg=(36,38,42),box=(24,27,78,82))

# 5) Release-note composites: replace the old embedded mark and visible old wordmark.
# 9.21.0 lyric-video watermark: word-only watermark in the preview.
p="docs/assets/releases/9.21.0/1_lyric_video.jpg"
im=load_image(p)
if im:
    ImageDraw.Draw(im).rectangle((178,376,235,393),fill=(35,65,118))
    ImageDraw.Draw(im).text((180,378),"Rymusix",font=font(8),fill=(235,239,246))
    register(p,im)
# Playlist import modal app mark.
patch_icon("docs/assets/releases/9.21.0/2_import.jpg",(343,747),48,bg=(28,28,28),box=(340,744,394,800))
# Wrapped header mark + wordmark.
patch_header("docs/assets/releases/9.21.0/3_wrapped.jpg",(162,307,326,339),(166,310),23,(194,312),10,fill=(0,0,0),label="RYMUSIX Wrapped 2026")
# Android Auto screen icon.
patch_icon("docs/assets/releases/9.21.0/4_car.jpg",(33,325),29,bg=(38,38,38),box=(30,322,65,359))
# Together header: rename Blaze Together to Rym Together.
patch_header("docs/assets/releases/9.21.0/5_together.jpg",(111,325,276,352),(114,328),24,(143,331),16,fill=(0,0,0),label="Rym Together")

# Export updated outputs to a staging folder and apply them to the Android branches.
branches=["main","weblate-rymusix-app","release/9.17.0"]
def git(*args):
    subprocess.run(["git",*args],check=True)
git("config","user.name","github-actions[bot]")
git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
git("fetch","origin")
for branch in branches:
    git("checkout","-B",branch,f"origin/{branch}")
    changed=[]
    for rel,out in outputs.items():
        target=ROOT/rel
        if target.exists():
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(out,target)
            changed.append(rel)
    if changed:
        git("add",*changed)
        staged=subprocess.run(["git","diff","--cached","--quiet"])
        if staged.returncode != 0:
            git("commit","-m","Replace embedded Blazify visuals with Rymusix sketch")
            git("push","origin",f"HEAD:{branch}")
    print(f"{branch}: updated {len(changed)} embedded visual files")

# Remove one-off tooling and the uploaded temporary source image from main only.
git("checkout","-B","main","origin/main")
for rel in [".github/scripts/rebuild_embedded_media.py",
            ".github/workflows/rebuild-embedded-visuals.yml",
            "rym_home_sketch_fitted(1).webp"]:
    if (ROOT/rel).exists():
        git("rm","-f","--",rel)
git("commit","-m","Remove temporary media replacement tooling and source image")
git("push","origin","HEAD:main")
print("Media rebrand complete; helper files and temporary sketch source removed.")
