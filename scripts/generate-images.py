#!/usr/bin/env python3
"""Generate all site images programmatically (no binary assets in git).
Run before build: python3 scripts/generate-images.py
Creates public/images/<slug>.jpg (1600x900), icons, og-default, profile, apple-icon."""
import hashlib, os, random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = [
 ("how-large-language-models-work","How Large Language Models Work","Artificial Intelligence"),
 ("data-structures-every-developer-should-master","Data Structures","Computer Science"),
 ("how-the-internet-actually-works","How the Internet Works","Internet & Security"),
 ("cybersecurity-fundamentals-complete-guide","Cybersecurity Fundamentals","Internet & Security"),
 ("algorithms-and-big-o-notation-explained","Algorithms & Big O","Computer Science"),
 ("operating-systems-explained-processes-memory","Operating Systems","Computer Science"),
 ("databases-sql-vs-nosql-complete-guide","SQL vs NoSQL","Computer Science"),
 ("how-compilers-turn-code-into-programs","How Compilers Work","Computer Science"),
 ("cloud-computing-explained-iaas-paas-saas","Cloud Computing","Software & Apps"),
 ("machine-learning-vs-deep-learning","ML vs Deep Learning","Artificial Intelligence"),
 ("git-and-github-complete-guide-for-beginners","Git & GitHub","Software & Apps"),
 ("how-search-engines-rank-pages","How Search Engines Rank","Tech How-To"),
]
PALETTES=[((16,42,32),(145,173,93)),((18,32,54),(96,165,250)),((44,24,60),(192,132,252)),((54,32,16),(251,191,36)),((12,44,48),(45,212,191)),((52,20,32),(251,113,133))]

def font(size,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def cover(slug,title,cat):
    seed=int(hashlib.md5(slug.encode()).hexdigest()[:8],16); rnd=random.Random(seed)
    bg,acc=PALETTES[seed%len(PALETTES)]; W,H=1600,900
    img=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(img,"RGBA")
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(bg[i]*(1-t*.45)) for i in range(3)))
    pts=[(rnd.randint(60,W-60),rnd.randint(60,H-200)) for _ in range(26)]
    for i,p in enumerate(pts):
        for q in pts[i+1:]:
            if abs(p[0]-q[0])+abs(p[1]-q[1])<420: d.line([p,q],fill=acc+(70,),width=2)
    for p in pts:
        r=rnd.randint(5,16); d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=acc+(200,))
    d.rounded_rectangle([90,H-330,W-90,H-90],radius=28,fill=(0,0,0,110))
    d.text((130,H-300),cat.upper(),font=font(34),fill=acc)
    words=title.split(); lines=[]; cur=""
    for w in words:
        if len(cur+" "+w)>34: lines.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    y=H-245
    for ln in lines[:2]: d.text((130,y),ln,font=font(64),fill=(255,255,255)); y+=78
    d.text((130,70),"MachineAcademy",font=font(40),fill=(255,255,255))
    out=os.path.join(ROOT,"public/images",slug+".jpg"); os.makedirs(os.path.dirname(out),exist_ok=True)
    img.save(out,quality=82,optimize=True); print(out)

def icon(path,size,label="M"):
    img=Image.new("RGB",(size,size),(24,35,29)); d=ImageDraw.Draw(img)
    m=size//8; d.rounded_rectangle([m,m,size-m,size-m],radius=size//5,fill=(145,173,93))
    f=font(int(size*.52)); box=d.textbbox((0,0),label,font=f)
    d.text(((size-(box[2]-box[0]))/2-box[0],(size-(box[3]-box[1]))/2-box[1]),label,font=f,fill=(27,43,24))
    os.makedirs(os.path.dirname(path),exist_ok=True); img.save(path); print(path)

if __name__=="__main__":
    for slug,title,cat in POSTS: cover(slug,title,cat)
    icon(os.path.join(ROOT,"public/icons/icon-192.png"),192)
    icon(os.path.join(ROOT,"public/icons/icon-512.png"),512)
    icon(os.path.join(ROOT,"app/apple-icon.png"),180)
    icon(os.path.join(ROOT,"public/profile-picture.png"),1024)
    # og-default 1200x630
    img=Image.new("RGB",(1200,630),(16,42,32)); d=ImageDraw.Draw(img)
    d.text((80,200),"MachineAcademy",font=font(92),fill=(255,255,255))
    d.text((84,330),"Computer Science & Technology, Explained",font=font(40,False),fill=(145,173,93))
    img.save(os.path.join(ROOT,"public/og-default.png")); print("og-default")
