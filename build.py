"""Run with Python 3 and Pillow. All artwork is drawn on a 480 by 200 grid."""
from PIL import Image, ImageDraw
from pathlib import Path
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
assets=ROOT/'assets'
assets.mkdir(exist_ok=True)
name='MRIGANKA DEY'
handle='@VELGARDEY'
# Project title, caption, repository and sprite
icons=[
 ['....#....','....#....','...##....','...#.#...','##.#.#.##','..#..##..','..#...#..','......#..','.........'],
 ['....#....','...###...','..#####..','.#######.','...###...','...###...','...###...','.........','#########'],
 ['.......##','......###','....##.##','.###.....','###......','.###.....','....##.##','......###','.......##'],
 ['.........','.#######.','#########','##.####.#','#...#.###','##.######','###...###','##.....##','.........']]
cards=[
 ('CHAOSYS','I TEST FAILURE AND RECOVERY','chaosys',icons[0]),
 ('YOK','I AUTOMATE DEPLOYMENTS','yok',icons[1]),
 ('LINUX SHARE','I BUILD LINUX TOOLS','linux-share',icons[2]),
 ('GAME SUITE','I MAKE BROWSER GAMES','games',icons[3])]
# Each character is five columns, least significant bit at the top
glyphs=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 @-./', """
7e1111117e 7f49494936 3e41414122 7f4141221c 7f49494941 7f09090901
3e41495172 7f0808087f 41417f4141 2040413f01 7f08142241 7f40404040
7f020c027f 7f0408107f 3e4141413e 7f09090906 3e4151215e 7f09192946
2649494932 01017f0101 3f4040403f 1f2040201f 7f2018207f 6314081463
0304780403 6151494543 3e4549513e 00427f4000 6251494946 2241494936
1814127f10 2745454539 3e49494932 0171090503 3649494936 264949493e
0000000000 3e415d551e 0808080808 0060600000 6010080403""".split()))
ink='#0b0b0c'
cream='#ededee'
colors=['#c5c5c8','#ececee','#ababaf','#dadadc','#48484c','#38383c']
def rect(x,y,w,h,c):
    d.rectangle((x,y,x+w-1,y+h-1),fill=c)
def word(x,y,s,k,c,extra=0):
    for ch in s:
        for i,b in enumerate(bytes.fromhex(glyphs[ch])):
            for j in range(7):
                if b>>j&1: rect(x+i*k,y+j*k,k+extra,k,c)
        x+=6*k
def sprite(x,y,rows,k,c):
    for j,row in enumerate(rows):
        for i,a in enumerate(row):
            if a=='#': rect(x+i*k,y+j*k,k,k,c)
def block(x,y,c):
    rect(x+1,y+1,16,16,c)
    rect(x+1,y+1,16,1,'#ffffff' if c in colors[:4] else '#66666a')
    rect(x+1,y+16,16,1,'#737377' if c in colors[:4] else '#29292c')

base=Image.new('RGB',(480,200),ink)
d=ImageDraw.Draw(base)
word(24,32,handle,1,'#aaaaae')
word(23,56,name,4,cream)
rect(24,106,256,1,'#29292c')
for x in range(316,470,18):
    for y in range(4,183,18):
        rect(x,y,1,1,'#343437')
# Four pieces complete two rows.
shapes=[[(0,0),(1,0),(1,1)],[(2,0),(3,0),(2,1),(3,1)],
        [(4,0),(5,0),(6,0),(4,1),(5,1)],[(7,0),(8,0),(6,1),(7,1)]]
X,Y=315,111
for i,h in enumerate([3,2,2,2,2,2,2,2,3]):
    for j in range(h):
        block(X+18*i,Y+18*(3-j),colors[4+(i//2+j)%2])

def frame(t):
    global d
    im=base.copy(); d=ImageDraw.Draw(im)
    stage,f=divmod(t,72)
    active=stage if f>=24 else (stage-1)%4
    title,caption,repo,icon=cards[active]
    c=colors[active]
    sprite(24,139,icon,2,c)
    word(58,132,caption,1,'#99999e')
    word(58,147,title,2,cream)
    for i in range(4):
        rect(226+14*i,155,10,2,c if i==active else '#37373b')
    for i in range(stage+1):
        a=f if i==stage else 40
        dy=-round(151*(1-(a/24)**1.55)) if a<24 else {25:-3,26:-2}.get(a,0)
        for u,v in shapes[i]:
            x,y=X+18*u,Y+18*v
            if a<24:
                for b in [0,13]:
                    for e in [0,13]:rect(x+1+b,y+1+e,3,3,'#48484c')
            if stage==3 and f>=54:
                shrink=min(8,max(0,f-54-abs(u-4)))
                if shrink<8:
                    rect(x+1+shrink,y+1+shrink,16-2*shrink,16-2*shrink,colors[i])
                continue
            block(x,y+dy,colors[i])
        if 24<=a<34:
            for j in range(5):
                q=a-24
                x=X+[18,54,96,135][i]+round((j-2)*(8+q))
                y=Y-3-round((3+j%2)*q-.23*q*q)
                rect(x,y,2,2,'#aaaaae' if q<5 else '#555559')
    return im.resize((960,400),Image.Resampling.NEAREST)
def arrow(x,y):
    sprite(x,y,['#######','.....##','....#.#','...#..#','..#...#','.#....#','#.....#'],1,cream)

import math

def tile(i,t):
    global d
    image=Image.new('RGB',(236,112),'#121214')
    d=ImageDraw.Draw(image)
    word(14,13,'0'+str(i+1),1,'#99999e')
    arrow(215,13)
    word(14,73,cards[i][0],2,cream)
    word(14,94,['FAULT TESTING / RUST','DEPLOY FROM GIT','FILE TRANSFER / RUST','3 BROWSER GAMES'][i],1,'#bdbdc1')
    dim='#48484f'
    mid='#99999f'
    if i==0:
        for x in range(46,193,8):
            for y in range(13,62,8):rect(x,y,1,1,dim)
        for x in (42,188):
            rect(x,32,8,10,mid)
            rect(x+2,34,4,6,ink)
        # A disturbance passes between two endpoints.
        prev=50,37
        for x in range(51,189):
            u=x-(5+t*3)
            y=37+round(19*math.sin(u*.47)*math.exp(-(u/16)**2))
            d.line([prev,(x,y)],fill=cream,width=2)
            prev=x,y
        rect(52+int(t*2.2),35,4,5,cream)
    elif i==1:
        for x in (70,132):
            rect(x,36,36,2,dim)
            offset=(t*2-(x-70))%120
            if offset<36:rect(x+offset,34,5,6,cream)
        for j,x in enumerate((56,118,180)):
            c=cream if (t-j*30)%60<17 else mid
            rect(x-14,23,29,29,c)
            rect(x-12,25,25,25,ink)
            if j==0:
                sprite(x-9,28,['..##.....','..##..##.','..#...##.','..#...#..','..#####..','..#......','..#......','..##.....','..##.....'],2,c)
            elif j==1:
                for k in range(3):
                    y=42-5*k-round((1+math.sin(t*math.pi/30))*k)
                    rect(x-8,y,17,3,c)
            else:
                sprite(x-9,28,icons[1],2,c)
    elif i==2:
        for x in (41,159):
            rect(x,22,36,27,mid)
            rect(x+2,24,32,23,ink)
            rect(x+16,49,4,5,mid)
            rect(x+9,54,18,2,mid)
        sprite(49,30,['#......','.#.....','..#....','.#.....','#..####'],2,cream)
        sprite(170,30,['###....','#######','#######','#######','#######'],2,cream)
        for x in range(82,157,5):rect(x,35,2,1,dim)
        for j in range(3):
            q=(t+10*j)%60
            if q<40:
                x=80+round(69*q/39)
                y=32-round(14*math.sin(math.pi*q/39))
                rect(x,y,7,8,cream)
                rect(x+4,y,3,3,dim)
    else:
        # A hopping knight, a word puzzle and a three-in-a-row match.
        for r in range(4):
            for k in range(4):
                x,y=58+(k-r)*7,35+(k+r)*3
                d.polygon([(x-7,y),(x,y-3),(x+7,y),(x,y+3)],fill=[dim,mid][(k+r)%2])
        q=(1-math.cos(t*math.pi/30))/2
        x=42+round(15*q)
        y=22-round(11*math.sin(math.pi*q))
        knight=['...##....','..####...','.######..','##.####..','#######..','...####..','..#####..','.#######.','#########']
        sprite(x,y+2,knight,2,ink)
        sprite(x,y,knight,2,cream)
        for j,ch in enumerate('PLAY'):
            rect(93+j*13,46,10,2,mid)
            if t>=9*j and t<55:word(93+j*13,29,ch,2,cream)
        for a in (173,186):
            rect(a,18,1,39,mid)
            rect(160,a-142,39,1,mid)
        for j,(a,b) in enumerate([(0,0),(2,0),(1,1),(0,2),(2,2)]):
            if t>=8*j:word(164+a*13,21+b*13,'XO'[j%2],1,cream)
        if t>=36:d.line((162,20,162+min(34,(t-36)*3),20+min(34,(t-36)*3)),cream,2)
    return image.resize((472,224),0)

def launch(t):
    global d
    slab=Image.new('RGB',(480,52),'#161618')
    d=ImageDraw.Draw(slab)
    word(24,19,'FLY MY PORTFOLIO',2,cream)
    for i in range(42):
        rect(237+(i*73-10*t//3)%200,5+(i*17)%42,1,1,'#838386')
    lift=round(3*math.sin(t*math.pi/30))
    for x,y,l in [(275,25,46),(298,21,19),(286,29,29)]:rect(x,y+lift,l-(t%4)*2,1,'#818186')
    sprite(323,15+lift,['##.........','.###.......','..####.....','...######..','###########','...######..','..####.....','.###.......','##.........'],2,cream)
    d.ellipse((380,10,410,40),fill='#78787d')
    d.ellipse((386,10,410,39),fill='#303033')
    for a in range(180):
        x=26*math.cos(a*math.pi/180)
        y=5*math.sin(a*math.pi/180)-.32*x
        rect(395+round(x),25+round(y),2,2,cream)
    arrow(449,22)
    return slab.resize((960,104),0)

def save(key,frames,still,duration):
    frames[still].save(assets/(key+'.png'))
    path=assets/(key+'.gif')
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=duration,loop=0,disposal=1)
    with Image.open(path) as gif:
        assert gif.info['loop']==0
        assert sum(gif.seek(i) or gif.info['duration'] for i in range(gif.n_frames))==len(frames)*duration

if __name__=='__main__':
    for i,(_,_,key,_) in enumerate(cards):
        save(key,[tile(i,(t+36+i*2)%60) for t in range(60)],0,80)
    save('launch',[launch(t) for t in range(60)],0,80)
    save('profile',[frame((t+88)%288) for t in range(288)],16,60)
    with ZipFile(ROOT.parent/'velgardey-profile.zip','w',8) as z:
        for path in [ROOT/'README.md',ROOT/'GAMES.md',ROOT/'build.py',*sorted(assets.glob('*'))]:
            z.write(path,path.relative_to(ROOT))
