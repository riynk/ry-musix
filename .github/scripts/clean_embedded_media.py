from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, shutil
ROOT=Path.cwd(); TMP=Path("/tmp/rymusix-final-cleanup");TMP.mkdir(parents=True,exist_ok=True)
blob=TMP/"reference.webp"
with blob.open("wb") as f: subprocess.run(["git","cat-file","blob","8329a08d441859a4d2a9f9f00bf62f03e93b16e8"],stdout=f,check=True)
sketch=Image.open(blob).convert("RGB")
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def ft(n):
    try:return ImageFont.truetype(B,max(8,int(n)))
    except:return ImageFont.load_default()
def tile(n):return sketch.resize((n,n),Image.Resampling.LANCZOS)
outputs={}
def load(path):return Image.open(ROOT/path).convert("RGB")
def reg(path,im):
    out=TMP/path;out.parent.mkdir(parents=True,exist_ok=True)
    if out.suffix.lower()==".jpg":im.save(out,"JPEG",quality=94,optimize=True)
    else:im.save(out,"PNG",optimize=True)
    outputs[path]=out

# Correct the first phone header and the tiny phone preview separately on the same canvas.
p="docs/assets/screens/screens-2.png"; im=load(p); d=ImageDraw.Draw(im)
# Remove the accidental label previously placed above the actual app bar.
d.rectangle((253,65,410,103),fill=(0,0,0))
# Replace the actual Blaze Together mark on the app bar.
d.rectangle((253,103,410,132),fill=(0,0,0))
im.paste(tile(19),(257,106))
ImageDraw.Draw(im).text((280,108),"Rym Together",font=ft(13),fill=(248,244,236))
# Replace the tiny legacy wordmark in the centre phone preview without leaving trailing letters.
d=ImageDraw.Draw(im);d.rectangle((674,181,781,207),fill=(0,0,0))
im.paste(tile(14),(677,185))
ImageDraw.Draw(im).text((695,186),"Rymusix",font=ft(8),fill=(248,244,236))
reg(p,im)

# Clear the last letters from the release-card app bar; preserve the main title and artwork.
p="docs/assets/releases/9.21.0/5_together.jpg";im=load(p);d=ImageDraw.Draw(im)
d.rectangle((109,315,350,350),fill=(0,0,0))
im.paste(tile(24),(113,319))
ImageDraw.Draw(im).text((143,321),"Rym Together",font=ft(16),fill=(245,237,225))
reg(p,im)

branches=["main","weblate-rymusix-app","release/9.17.0"]
subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
subprocess.run(["git","fetch","origin"],check=True)
for branch in branches:
    subprocess.run(["git","checkout","-B",branch,f"origin/{branch}"],check=True)
    changed=[]
    for path,out in outputs.items():
        target=ROOT/path
        if target.exists():shutil.copy2(out,target);changed.append(path)
    if changed:
        subprocess.run(["git","add",*changed],check=True)
        if subprocess.run(["git","diff","--cached","--quiet"]).returncode!=0:
            subprocess.run(["git","commit","-m","Clean remaining embedded Rymusix brand labels"],check=True)
            subprocess.run(["git","push","origin",f"HEAD:{branch}"],check=True)
    print(f"{branch}: updated {len(changed)} final areas")
subprocess.run(["git","checkout","-B","main","origin/main"],check=True)
for path in [".github/scripts/clean_embedded_media.py",".github/workflows/clean-embedded-media.yml"]:
    if (ROOT/path).exists():subprocess.run(["git","rm","-f","--",path],check=True)
subprocess.run(["git","commit","-m","Remove final media cleanup helper"],check=True)
subprocess.run(["git","push","origin","HEAD:main"],check=True)
print("Final embedded image clean-up complete.")
