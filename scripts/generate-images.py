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
PALETTES=[((20,16,64),(167,139,250)),((8,47,73),(56,189,248)),((6,60,50),(45,212,191)),((70,12,20),(248,113,113)),((66,40,4),(251,191,36)),((30,30,36),(163,230,53)),((50,20,70),(232,121,249)),((10,50,30),(74,222,128)),((12,40,80),(96,165,250)),((80,30,60),(251,146,60)),((24,24,27),(250,204,21)),((8,60,70),(34,211,238))]
MOTIF={"how-large-language-models-work":"neural","data-structures-every-developer-should-master":"tree","how-the-internet-actually-works":"globe","cybersecurity-fundamentals-complete-guide":"shield","algorithms-and-big-o-notation-explained":"chart","operating-systems-explained-processes-memory":"windows","databases-sql-vs-nosql-complete-guide":"database","how-compilers-turn-code-into-programs":"code","cloud-computing-explained-iaas-paas-saas":"cloud","machine-learning-vs-deep-learning":"layers","git-and-github-complete-guide-for-beginners":"branch","how-search-engines-rank-pages":"search"}

def font(size,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def cover(slug,title,cat):
    out=os.path.join(ROOT,f"public/images/{slug}.jpg")
    if os.path.exists(out) and os.path.getsize(out)>20000:
        print("keep existing AI image",out); return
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

    motif=MOTIF.get(slug,"neural"); cx,cy=1150,300
    if motif=="neural":
        layers=[[180,300,420],[150,270,390,510],[210,360]]
        pts2=[[(850+i*220,y) for y in l] for i,l in enumerate(layers)]
        for a,b in zip(pts2,pts2[1:]):
            for p in a:
                for q in b: d.line([p,q],fill=acc+(160,),width=3)
        for l in pts2:
            for p in l: d.ellipse([p[0]-26,p[1]-26,p[0]+26,p[1]+26],fill=acc,outline=(255,255,255),width=4)
    elif motif=="tree":
        nodes=[(1150,140),(950,280),(1350,280),(850,430),(1050,430),(1250,430),(1450,430)]
        for a,b in [(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)]: d.line([nodes[a],nodes[b]],fill=acc,width=6)
        for p in nodes: d.ellipse([p[0]-42,p[1]-42,p[0]+42,p[1]+42],fill=acc,outline=(255,255,255),width=4)
    elif motif=="globe":
        d.ellipse([900,90,1400,590],outline=acc,width=10)
        for x in [1025,1150,1275]: d.ellipse([x-125,90,x+125,590],outline=acc+(180,),width=4)
        for y in [215,340,465]: d.line([(900,y),(1400,y)],fill=acc+(180,),width=4)
    elif motif=="shield":
        d.polygon([(1150,80),(1400,170),(1400,360),(1150,580),(900,360),(900,170)],fill=acc+(70,),outline=acc,width=10)
        d.line([(1020,330),(1120,430),(1300,230)],fill=(255,255,255),width=22)
    elif motif=="chart":
        d.line([(880,520),(880,120)],fill=(255,255,255),width=6); d.line([(880,520),(1450,520)],fill=(255,255,255),width=6)
        for i,h in enumerate([90,160,250,380]): d.rectangle([950+i*120,520-h,1030+i*120,520],fill=acc)
        d.line([(920,470),(1080,380),(1220,300),(1420,140)],fill=(255,255,255),width=8)
    elif motif=="windows":
        for i,(x,y) in enumerate([(880,120),(1050,200),(1220,120)]):
            d.rounded_rectangle([x,y,x+300,y+230],radius=18,fill=acc+(90+i*40,),outline=(255,255,255),width=4)
            d.rectangle([x,y,x+300,y+44],fill=acc)
    elif motif=="database":
        for x in [950,1250]:
            d.ellipse([x,130,x+260,230],fill=acc); d.rectangle([x,180,x+260,470],fill=acc+(150,)); d.ellipse([x,420,x+260,520],fill=acc)
    elif motif=="code":
        d.text((880,170),"</>",font=font(260),fill=acc)
        d.text((920,460),"{ ; }",font=font(110),fill=(255,255,255))
    elif motif=="cloud":
        for x,y,r in [(1000,340,150),(1150,260,190),(1320,340,150)]: d.ellipse([x-r,y-r,x+r,y+r],fill=acc+(200,))
        d.rectangle([880,330,1450,470],fill=acc+(200,))
    elif motif=="layers":
        for i in range(4):
            y=150+i*95; d.polygon([(1150,y),(1450,y+70),(1150,y+140),(850,y+70)],fill=acc+(90+i*45,),outline=(255,255,255))
    elif motif=="branch":
        d.line([(980,520),(980,150)],fill=acc,width=12); d.line([(980,320),(1280,220),(1280,120)],fill=acc,width=12); d.line([(980,430),(1280,430)],fill=acc,width=12)
        for p in [(980,150),(1280,120),(980,520),(1280,430)]: d.ellipse([p[0]-34,p[1]-34,p[0]+34,p[1]+34],fill=(255,255,255),outline=acc,width=8)
    elif motif=="search":
        d.ellipse([920,110,1320,510],outline=acc,width=28); d.line([(1240,430),(1470,600)],fill=acc,width=42)
        for i,w in enumerate([220,160,190]): d.rectangle([990,210+i*80,990+w,240+i*80],fill=(255,255,255))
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
