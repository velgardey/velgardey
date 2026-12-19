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
cards=[
 ('CHESS ROGUE','I BUILD GAMES','chess-rogue',['...##....','..####...','.######..','##.####..','#######..','...####..','..#####..','.#######.','#########']),
 ('FRACTAL TREE','I DRAW WITH CODE','fractal-tree',['....#....','.#..#..#.','###.#.###','.##.#.##.','..#####..','....#....','....#....','...###...','..#####..']),
 ('LINUX SHARE','I MAKE TOOLS','linux-share',['.......##','......###','....##.##','.###.....','###......','.###.....','....##.##','......###','.......##'])]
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
colors=['#c5c5c8','#ececee','#ababaf','#48484c','#38383c']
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
    rect(x+1,y+1,16,1,'#ffffff' if c in colors[:3] else '#66666a')
    rect(x+1,y+16,16,1,'#737377' if c in colors[:3] else '#29292c')

base=Image.new('RGB',(480,200),ink)
d=ImageDraw.Draw(base)
word(24,32,handle,1,'#aaaaae')
word(23,56,name,4,cream)
rect(24,106,256,1,'#29292c')
for x in range(316,470,18):
    for y in range(4,183,18):
        rect(x,y,1,1,'#343437')
# Three custom pieces complete the top two rows.
shapes=[[(0,0),(1,0),(2,0),(1,1),(2,1)],[(3,0),(4,0),(5,0),(3,1),(4,1),(5,1)],[(6,0),(7,0),(8,0),(6,1),(7,1)]]
X,Y=315,111
for i,h in enumerate([3,2,2,2,2,2,2,2,3]):
    for j in range(h):
        block(X+18*i,Y+18*(3-j),colors[3+(i//2+j)%2])

def frame(t):
    global d
    im=base.copy(); d=ImageDraw.Draw(im)
    stage,f=    stage,f=divmod(t,72)
    active=stage if f>=24 else (stage-1)%3
    title,caption,repo,icon=cards[active]
    c=colors[active]
    sprite(24,139,icon,2,c)
    word(58,132,caption,1,'#99999e')
    word(58,147,title,2,cream)
    for i in range(3):
        rect(240+14*i,155,10,2,c if i==active else '#37373b')
    for i in range(stage+1):
        a=f if i==stage else 40
        dy=-round(151*(1-(a/24)**1.55)) if a<24 else {25:-3,26:-2}.get(a,0)
        for u,v in shapes[i]:
            x,y=X+18*u,Y+18*v
            if a<24:
                for b in [0,13]:
                    for e in [0,13]:rect(x+1+b,y+1+e,3,3,'#48484c')
            if stage==2 and f>=54:
                shrink=min(8,max(0,f-54-abs(u-4)))
                if shrink<8:
                    rect(x+1+shrink,y+1+shrink,16-2*shrink,16-2*shrink,colors[i])
                continue
            block(x,y+dy,colors[i])
        if 24<=a<34:
            for j in range(5):
                q=a-24
                x=X+i*54+27+round((j-2)*(8+q))
                y=Y-3-round((3+j%2)*q-.23*q*q)
                rect(x,y,2,2,'#aaaaae' if q<5 else '#555559')
    return im.resize((960,400),Image.Resampling.NEAREST)
def arrow(x,y):
    sprite(x,y,['#######','.....##','....#.#','...#..#','..#...#','.#....#','#.....#'],1,cream)

def links():
    global d
    import math
    for i,(title,caption,repo,icon) in enumerate(cards):
        tile=Image.new('RGB',(156,116),'#121214')
        d=ImageDraw.Draw(tile)
        word(12,12,'0'+str(i+1),1,'#99999e')
        arrow(137,12)
        if i==0:
            for row in range(4):
                for col in range(4):
                    x,y=78+(col-row)*12,29+(col+row)*6
                    d.polygon([(x-12,y),(x,y-6),(x+12,y),(x,y+6)],fill=['#303033','#646468'][(row+col)%2])
            sprite(63,19,icon,3,ink)
            sprite(63,16,icon,3,cream)
        elif i==1:
            def branch(x,y,a,l,n):
                u=x+l*math.sin(a)
                v=y-l*math.cos(a)
                d.line((round(x),round(y),round(u),round(v)),cream if n>2 else '#acacaf',max(1,n-3))
                if n:
                    for side in (-1,1):branch(u,v,a+side*.53,l*.74,n-1)
            branch(78,69,0,17,6)
        else:
            for x in (37,93):
                rect(x,31,26,22,'#acacaf')
                rect(x+2,33,22,18,ink)
                rect(x+11,53,4,4,'#acacaf')
                rect(x+6,57,14,2,'#acacaf')
            for x in range(68,90,8):rect(x,40,4,4,cream)
            sprite(43,37,['#......','.#.....','..#....','.#.....','#..####'],2,cream)
            sprite(99,37,['###....','#######','#######','#######','#######'],2,cream)
        word(12,78,title,2,cream)
        word(12,98,['RANDOMIZED PIECES','CANVAS / JAVASCRIPT','FILE SHARING / RUST'][i],1,'#aaaab0')
        tile.resize((312,232),0).save(assets/(repo+'.png'))
    slab=Image.new('RGB',(480,52),'#161618')
    d=ImageDraw.Draw(slab)
    word(24,19,'FLY MY PORTFOLIO',2,cream)
    for i in range(42):
        rect(237+(i*73)%200,5+(i*17)%42,1,1,'#838386')
    for x,y,l in [(275,25,46),(298,21,19),(286,29,29)]:rect(x,y,l,1,'#818186')
    sprite(323,15,['##.........','.###.......','..####.....','...######..','###########','...######..','..####.....','.###.......','##.........'],2,cream)
    d.ellipse((380,10,410,40),fill='#78787d')
    d.ellipse((386,10,410,39),fill='#303033')
    for a in range(180):
        x=26*math.cos(a*math.pi/180)
        y=5*math.sin(a*math.pi/180)-.32*x
        rect(395+round(x),25+round(y),2,2,cream)
    arrow(449,22)
    slab.resize((960,104),0).save(assets/'launch.png')

if __name__=='__main__':
    links()
    frames=[frame(t) for t in range(216)]
    frames[185].save(assets/'profile.png')
    frames=frames[88:]+frames[:88]
    frames[0].save(assets/'profile.gif',save_all=True,append_images=frames[1:],duration=60,loop=0,disposal=1)
    with Image.open(assets/'profile.gif') as gif:
        assert gif.info['loop']==0
        assert sum(gif.seek(i) or gif.info['duration'] for i in range(gif.n_frames))==12960
    with ZipFile(ROOT.parent/'velgardey-profile.zip','w',8) as z:
        for path in [ROOT/'README.md',ROOT/'build.py',*sorted(assets.glob('*.png')),assets/'profile.gif']:
            z.write(path,path.relative_to(ROOT))
