"""Typeset the book from the checked-in chapters and companion examples."""
import math
import random
import re
from figures import figure
from evidence import read_evidence
import os
from pathlib import Path
from xml.sax.saxutils import escape
from collections import defaultdict
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

root = Path(__file__).resolve().parents[1]
os.chdir(root)
ms = Path("manuscript")
W, H = 504, 684
L, R = 46, 458
width = R - L
navy, ink, teal, copper = "#102A40", "#162F42", "#006E6A", "#AC421E"
pale, sand, grey = "#E6F4F0", "#FFF1E5", "#496376"
rule, white, mint, orange = "#B8D1D3", "#FFFFFF", "#85EDCF", "#FF946B"
for key, filename in dict(S="open-sans/OpenSans-Regular", B="open-sans/OpenSans-Bold",
                          X="open-sans/OpenSans-ExtraBold", T="noto/NotoSerif-Regular",
                          D="dejavu/DejaVuSans", M="dejavu/DejaVuSansMono").items():
    fonts.registerFont(TTFont(key, f"/usr/share/fonts/truetype/{filename}.ttf"))
pdf = Canvas("AI-for-Cancer-Research-and-Clinical-Care.pdf", pagesize=(W,H),
             invariant=1, pageCompression=1)
pdf.setTitle("AI for Cancer Research and Clinical Care")
pdf.setSubject("A practical guide to data, models and clinical evaluation")
pdf.setAuthor("Cancer Guide project")
url = "https://github.com/mnescot/cancer-guide"
parts = {1:"Designing a study", 6:"Molecular and imaging data", 11:"Learning across modalities",
         13:"Discovery and clinical practice", 21:"Cloud and governance", 26:"Worked project"}
def sections(txt):
    return [b.split("\n", 1) for b in re.split("^## ", txt.strip(), flags=re.M)[1:]]
preface = sections((ms/"preface.md").read_text())
intro_pages = sections((ms/"introduction.md").read_text())
detail, seminar = {}, {}
chapters, extra, features = {}, defaultdict(list), {}
for entry in (ms/"extra.md").read_text().strip().split("\n@@\n"):
    header, content = entry.split("\n",1)
    n,title,file = header.split("|")
    extra[int(n)].append((title,file,content.split("\n%%\n")))
for entry in (ms/"frontier.md").read_text().strip().split("\n@@\n"):
    header, content = entry.split("\n",1)
    n,title = header.split("|")
    features[int(n)] = (title,content)
def rows(file):
    return [r.split("|") for r in (ms/(file+".tsv")).read_text().splitlines()]
sources = rows("sources")
refnum = {k:i+1 for i,(k,*_) in enumerate(sources)}
for f in sorted(ms.glob("[0-9][0-9].md")):
    title,body = f.read_text().strip().split("\n",1)
    main, refs = body.rsplit("Sources: ",1)
    if "## In depth" in main:
        start,rest = main.split("## In depth")
        end,lab = rest.split("\n---\n")
        study,prompt = end.split("\n### ",1)
        detail[int(f.stem)] = sections(study)
        seminar[int(f.stem)] = ("### "+prompt).strip()
        main=start.strip()+"\n\n---\n"+lab
    chapters[int(f.stem)] = (title[2:], *[s.strip() for s in main.split("\n---\n")],
                             [refnum[k] for k in refs.split(",")])
assert set(refnum.values()) == {i for *_, refs in chapters.values() for i in refs} | {refnum["SCORE"]}
evidence = read_evidence(sources)
per_page = 8
ref_pages=math.ceil(len(sources)/per_page)
plates = {}
for article in (ms/"figures.md").read_text().strip().split("\n@@\n"):
    header, description, first, second = article.splitlines()
    n, name = header.split("|")
    plates[int(n)] = (name, description, first, second)
starts = {}
nextpage = 8 + len(preface) + len(intro_pages)
for i in chapters:
    starts[i] = nextpage
    nextpage += 3 + len(detail.get(i,[])) + int(i in seminar) + int(i in plates) + len(extra[i]) + (i in features)
course = sections((ms/"course.md").read_text())
back = nextpage + len(course)
page = 0
def rect(x,y,w,h,c):
    pdf.setFillColor(HexColor(c))
    pdf.rect(x,H-y-h,w,h,stroke=0,fill=1)
def line(x,y,x2,y2,c=rule,wt=.6):
    pdf.setStrokeColor(HexColor(c))
    pdf.setLineWidth(wt)
    pdf.line(x,H-y,x2,H-y2)
def dot(x,y,r,c):
    pdf.setFillColor(HexColor(c))
    pdf.circle(x,H-y,r,fill=1,stroke=0)
def sw(t,f,s):
    return fonts.stringWidth(t,f,s)
def label(x,y,t,size=10,font="B",color=ink,align="left",limit=None):
    if limit:
        size = min(size, size * limit/max(.01,sw(t,font,size)))
    assert sw(t,font,size) <= W + .1, t
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font,size)
    draw = {"left":pdf.drawString,"right":pdf.drawRightString,"center":pdf.drawCentredString}
    draw[align](x,H-y-size*.85,t)
def link(target,x,y,w,h):
    box = (x,H-y-h,x+w,H-y)
    if str(target).startswith("https://"):
        pdf.linkURL(target,box,relative=0,thickness=0)
    else:
        pdf.linkRect("",str(target),box,relative=0,thickness=0)
def para(text,y,size=10.6,lead=15.6,x=L,w=width,font="T",c=ink,draw=True):
    style = ParagraphStyle("p",fontName=font,fontSize=size,leading=lead,textColor=HexColor(c))
    html = re.sub(r"\[([A-Za-z0-9]+)\]", lambda m: f'<a href="#ref{refnum[m[1]]}" color="{teal}">[{refnum[m[1]]}]</a>' if m[1] in refnum else m[0], escape(text))
    p = Paragraph(html,style)
    _,h = p.wrap(w,900)
    if draw:
        p.drawOn(pdf,x,H-y-h)
    return y+h
def begin(key,title,head="Field guide",level=0):
    global page
    if page: pdf.showPage()
    page += 1
    pdf.bookmarkPage(str(key))
    pdf.addOutlineEntry(title,str(key),level=level,closed=False)
    if page == 1: return
    label(L,22,head.upper(),8,"B",teal,limit=320)
    label(R,22,"CONTENTS   /   INDEX",8,"B",grey,"right")
    link("toc",373,19,48,16)
    link("index",429,19,30,16)
    line(L,39,R,39)
    line(L,643,R,643)
    label(L,652,"AI for Cancer Research and Clinical Care",8.2,"S",grey)
    label(R,650,str(page).zfill(3),10,"B",teal,"right")
def heading(title,y=56):
    label(L,y,title,23,"X",navy,limit=width)
    return y+39
def table(content,y,draw):
    total = 0
    lines = [r.split("|")[1:] for r in content]
    widths = [129,146,137]
    for i,row in enumerate(lines):
        ht = 23
        if draw:
            rect(L,y,width,ht,navy if not i else ("#EFF6F6" if i%2 else "#F8FAFA"))
        x = L
        for t,w in zip(row,widths):
            if draw:
                label(x+7,y+6.5,t,9,"B" if not i or x==L else "S",white if not i else ink,limit=w-12)
            x += w
        y += ht
    return y
def graphic(name,y):
    rect(L,y,width,148,"#F0F6F6")
    if name=="prevalence":
        label(L+12,y+9,"POSITIVE RESULTS PER 10,000 SCREENS",8.4,"B",navy)
        for j,(a,b,p) in enumerate([(9,499.5,"0.1%"),(90,495,"1%"),(450,475,"5%")]):
            yy=y+32+27*j
            label(L+12,yy,p,9,"B",ink)
            rect(105,yy,a*.265,13,teal)
            rect(105+a*.265,yy,b*.265,13,copper)
            label(114+(a+b)*.265,yy+1,f"{a/(a+b):.1%} PPV",8.7)
        for x,t,c in [(58,"True positives",teal),(158,"False positives",copper)]:
            rect(x,y+122,9,9,c)
            label(x+14,y+121,t,8.5,"B",ink)
        label(R-12,y+121,"Left labels show prevalence",8.5,"S",grey,"right")
    elif name=="incidence":
        label(L+12,y+9,"FIRST EVENTS IN FIVE PEOPLE",8.3)
        for j,(t,v) in enumerate([("Entry",[1,0,0]),("Time 1",[.8,0,.2]),("Time 2",[.6,.2,.2]),("Time 3",[.3,.5,.2])]):
            yy=y+30+21*j
            label(L+12,yy,t,9)
            x=117
            for a,c in zip(v,[navy,teal,copper]):
                if not a: continue
                rect(x,yy,322*a,15,c)
                label(x+161*a,yy+3,f"{a:.0%}",8.5,"B",white,"center")
                x+=322*a
        for x,t,c in [(58,"Event free",navy),(180,"Relapse",teal),(292,"Death before relapse",copper)]:
            rect(x,y+123,9,9,c)
            label(x+14,y+122,t,8.5,"B",ink)
    elif name=="geometry":
        label(L+12,y+9,"THE SAME ONE-VOXEL SHIFT",8.5)
        for j,dx in enumerate([10,55]):
            x=60+j*170
            for k in range(4):
                rect(x+dx*k,y+40,dx-1,44,teal if k==1 else "#C2DCDD")
            line(x+dx*1.5,y+92,x+dx*2.5,y+92,copper,1.7)
            for px in [x+dx*1.5,x+dx*2.5]: line(px,y+88,px,y+96,copper,1.7)
            label(x,y+103,["In plane     0.7 mm","Through plane     5.0 mm"][j],9.5,"B",navy)
        label(L+12,y+126,"Both shifts give Dice 0.75 for the cube in this chapter. Schematic spacing.",8.7,"S",grey)
    elif name=="similarity":
        for i,row in enumerate([[.8,1,0],[1,.8,.6],[.6,0,1]]):
            label(58,y+36+i*34,"Image "+str(i+1),8.7)
            label(120+i*54,y+12,"Text "+str(i+1),8.7)
            for j,v in enumerate(row):
                x,yy=111+j*54,y+26+i*34
                rect(x,yy,52,32,{0:"#D8EBE7",.6:"#72D4BB",.8:teal,1:navy}[v])
                label(x+26,yy+10,f"{v:.1f}",9.7,"B",white if v>.7 else ink,"center")
                if i==j: line(x,yy+31,x+52,yy+31,orange,3)
        label(295,y+23,"Cosine similarity",11,"B",navy)
        para("Coral marks the true pairs. The largest value in each of the first two rows belongs to the wrong report.",y+47,9.5,13.8,295,147,"S")
    else:
        assert name=="calibration"
        x0,y0=83,y+119
        for i in (0,.5,1):
            line(x0,y0-103*i,x0+185,y0-103*i)
            label(x0-7,y0-103*i-4,str(i),8,"S",grey,"right")
            label(x0+i*185,y0+4,str(i),8,"S",grey,"center")
        line(x0,y0,x0+185,y0-103,grey,1)
        for i,(n,k) in enumerate([(100,12),(80,20),(50,25),(25,15),(10,7)]):
            x=x0+(.1+.2*i)*185
            f=k/n
            mid=(f+1.96**2/(2*n))/(1+1.96**2/n)
            half=1.96*math.sqrt(f*(1-f)/n+1.96**2/(4*n*n))/(1+1.96**2/n)
            line(x,y0-103*(mid-half),x,y0-103*(mid+half),teal,1.8)
            dot(x,y0-f*103,3.4,copper)
        label(294,y+16,"Observed vs predicted",10,"B",navy)
        para("Horizontal axis shows predicted risk. Vertical bars give 95% Wilson intervals for observed rates. Group sizes fall from 100 to 10 from left to right.",y+39,9.3,13.2,294,150,"S")
    return y+148
def flow(body,y,sz,draw=True):
    items=body.strip().splitlines()
    for i,t in enumerate(items):
        if not t: continue
        if t.startswith("|"):
            return table(items[i:],y+6,draw)
        if t.startswith("!"):
            return graphic(t[1:],y+4) if draw else y+152
        if t.startswith("= "):
            if draw:
                rect(L,y,width,28,pale)
                rect(L,y,2.4,28,teal)
                label(W/2,y+7.5,t[2:],10.6,"D",navy,"center",width-19)
            y+=36
        elif t.startswith("### "):
            if draw: label(L,y+4,t[4:],13.8,"B",teal,limit=width)
            y+=27
        elif t.startswith("## "):
            if draw: label(L,y+3,t[3:],14.3,"B",teal,limit=width)
            y+=26
        elif t.startswith("> "):
            y+=6
            end=para(t[2:],y+10,10,14,L+14,width-28,"S",navy,False)+10
            if draw:
                rect(L,y,width,end-y,pale)
                rect(L,y,3,end-y,teal)
                para(t[2:],y+10,10,14,L+14,width-28,"S",navy)
            y=end
        else:
            y=para(t,y,sz,sz*1.46,draw=draw)+9
    return y
def fit(body,y,limit=629,size=11.1):
    while size>9.02 and flow(body,y,size,False)>limit: size-=.1
    assert size>=9.05,(page,size)
    end = flow(body,y,size)
    print(page,round(size,1),int(end))
    return end
def codeblock(code,y,maxheight=330):
    lines=code.rstrip().replace("\n\n\n","\n\n").splitlines()
    size=min(9.35,maxheight/(1.42*len(lines)),(width-24)/(.604*max(map(len,lines))))
    step=size*1.42
    h=step*len(lines)+19
    rect(L,y,width,h,navy)
    for i,l in enumerate(lines):
        clr=mint if l.strip().startswith(("#","assert","print")) else white
        label(L+11,y+9+step*i,l,size,"M",clr)
    return y+h+13
def cover():
    begin("cover","AI for Cancer Research and Clinical Care")
    rect(0,0,W,H,navy)
    rnd = random.Random(92)
    # An original, procedural tissue section with a connected cell neighborhood.
    def gland(cx,cy,rx,ry,angle,base,light,n):
        def point(a,r):
            factor = r*(1+.075*math.sin(a*4+cx)+.06*math.sin(a*3+cy))
            u,v=rx*math.cos(a)*factor,ry*math.sin(a)*factor
            return (cx+math.cos(angle)*u-math.sin(angle)*v,
                    cy+math.sin(angle)*u+math.cos(angle)*v)
        for i in range(n*8):
            theta = rnd.uniform(0,2*math.pi)
            x,y=point(theta,rnd.uniform(.43,1.07))
            dot(x,y,rnd.uniform(.4,1.9),base)
        for j in range(3):
            pts=[point(2*math.pi*i/(n+j*4),.53+j*.205+rnd.uniform(-.055,.055)) for i in range(n+j*4)]
            for p,q in zip(pts,pts[1:]+pts[:1]):
                line(*p,*q,base,.8)
            for p in pts:
                dot(*p,rnd.uniform(3,5.8),rnd.choice([base,light,light]))
                dot(*p,rnd.uniform(1,2.8),navy)
    for x,y,rx,ry,a,n in [(72,454,95,57,-.8,25),(199,378,76,53,.4,23),
                          (404,388,116,65,-.37,30),(453,539,81,74,.1,21),
                          (130,574,95,48,.4,25),(-7,330,64,45,.1,18)]:
        gland(x,y,rx,ry,a,"#216570","#58B8B1",n)
    gland(286,504,114,74,-.71,"#AF5643",orange,32)
    chain=[(0,575),(75,538),(137,507),(203,438),(281,455),(352,407),(388,476),(478,449),(504,386)]
    for p,q in zip(chain,chain[1:]): line(*p,*q,mint,1.1)
    for p in chain:
        dot(*p,5,navy)
        dot(*p,3.4,mint)
    rect(0,618,W,66,navy)
    rect(L,41,30,4,orange)
    label(87,37,"GRADUATE TEXTBOOK     /     REVISED SECOND EDITION",10,"B",mint)
    label(L,75,"AI for Cancer",50,"X",white,limit=width)
    label(L,134,"Research and",50,"X",white,limit=width)
    label(L,193,"Clinical Care",50,"X",white,limit=width)
    label(L,262,"From molecular data to clinical decisions",17,"S",mint)
    line(L,630,R,630,"#49707A")
    label(L,647,"26 CHAPTERS     /     PYTHON + JUPYTER",10,"B",white)
    label(R,647,"02.1",10,"B",orange,"right")
cover()
def essay(key, title, body, running, tag, level=1):
    begin(key,title,running,level)
    label(L,56,tag.upper(),9,"X",copper)
    y=heading(title,77)
    fit(body,y,630,11.2)
for j,(name,body) in enumerate(preface):
    essay("preface" if j==0 else f"preface{j}",name,body,"Revised second edition","Graduate textbook",int(j>0))
    if name == "How to audit a claim":
        evidence_guide = f"preface{j}"
        for x,caption,file in [(L, "Review and corrections", "REVIEW.md"),
                               (L+202, "Source-by-source evidence", "REFERENCES.md")]:
            label(x,608,caption,9.9,"B",teal)
            link(url+"/blob/main/"+file,x,604,182,20)
for j,(start,end) in enumerate([(1,13),(13,27)]):
    begin(["toc","toc2"][j],"Contents "+str(j+1),"Contents   /   "+str(j+1)+" of 2")
    y=heading("Contents")
    def tocrow(text,num,target,y,prefix=""):
        label(L+2,y+1,prefix,9.6,"B",copper)
        label(L+32,y,text,11.1,"S",ink,limit=325)
        label(R,y,str(num),10.8,"B",teal,"right")
        link(target,L,y-3,width,19)
        line(L,y+18,R,y+18,"#DBE5E7",.45)
        return y+25
    if j==0:
        y=tocrow("Preface",2,"preface",y)
        y=tocrow("Introduction",4+len(preface),"intro",y)
        y=tocrow("Eight centers as a guide to scope",4+len(preface)+len(intro_pages),"centers0",y)
        y=tocrow("Disease-specific questions",6+len(preface)+len(intro_pages),"paths0",y)
    for n in range(start,end):
        if n in parts:
            label(L,y+6,parts[n].upper(),9.4,"X",teal)
            y+=27
        y=tocrow(chapters[n][0],starts[n],f"ch{n}",y,f"{n:02}")
    if j==1:
        y=tocrow("Course project, examination and grading",nextpage,"course",y)
        y=tocrow("Glossary",back,"glossary",y)
        y=tocrow("Sources and further reading",back+2,"sources",y)
        y=tocrow("Subject index",back+2+ref_pages,"index",y)
    else:
        label(L,608,"CONTINUE TO CHAPTERS 13–26   >",9.6,"B",teal)
        link("toc2",L,602,220,22)
    assert y<=642,y
for j,(name,body) in enumerate(intro_pages):
    essay("intro" if j==0 else f"intro{j}",name,body,"Introduction","Foundations   /   "+str(j+1),int(j>0))
label(L,610,url,10.25,"B",teal)
link(url,L,605,width,21)
for section,title,desc in [
    ("centers","Eight centers as a guide to scope",
     "These public program links frame the breadth of oncology. Each exercise below is fictional. No institutional participation, endorsement or use of these systems is implied."),
    ("paths","Disease-specific questions",
     "Use these design questions to adapt a method to a disease service. The chapter links lead to measurement, modeling and evaluation techniques throughout the book.")]:
    for j in range(2):
        begin(section+str(j),title+" "+str(j+1),"Reading map   /   "+str(j+1)+" of 2")
        y=heading(title)
        para(desc,y,10.4,15)
        for i,row in enumerate(rows(section)[4*j:4*j+4]):
            y=152+121*i
            name,*info,txt,links=row
            line(L,y,R,y)
            label(L,y+10,name,13.3,"B",teal,limit=width-110)
            if info:
                label(L,y+31,info[1],9.6,"B",grey)
                link("https://"+info[0],L,y+6,width-112,23)
            bottom=para(txt,y+(50 if info else 36),10.1,14.5)
            assert bottom <= y+120,(bottom,y,row)
            for k,idx in enumerate(reversed(links.split(","))):
                x=R-23-27*k
                rect(x,y+9,23,18,pale)
                label(x+11.5,y+13,idx,8.4,"B",teal,"center")
                link("ch"+str(int(idx)),x,y+9,23,18)
for i,(title,one,two,lab,refs) in chapters.items():
    assert starts[i]==page+1
    n=f"{i:02}"
    part=parts[max(k for k in parts if k<=i)]
    head=f"Chapter {n}   /   "+title
    begin("ch"+str(i),n+"   "+title,part)
    rect(L,58,41,37,navy)
    label(L+20.5,64,n,21,"X",mint,"center")
    label(100,61,title,23,"X",navy,limit=R-100)
    fit(one,115)
    begin("method"+n,"Method",head,1)
    fit(two,60,627,11.35)
    for j,(name,body) in enumerate(detail.get(i,[])):
        if name != "A decision memo for the service":
            essay(f"study{n}_{j}",name,body,head,f"Section {i}.{j+1}")
    if i in plates:
        name,desc,first,second=plates[i]
        begin("plate"+n,name,head,1)
        label(L,55,"FIGURE "+n+".1     /     READING THE DATA",9.1,"X",copper)
        y=heading(name,76)
        y=para(desc,y,10.5,15.2)+13
        pdf.drawImage(figure(i),L,H-y-227,width,227)
        line(L,y+239,R,y+239)
        fit(first+"\n"+second,y+253,627,10.75)
    if i in features:
        key,body=features[i]
        begin("frontier"+n,key,head,1)
        label(L,57,"RESEARCH FRONTIER",9.1,"X",copper)
        fit(body,heading(key,78),629,10.8)
    folder=Path("companion/ch"+n)
    topic,*body=lab.split("\n")
    begin("lab"+n,topic[3:],head,1)
    label(L,55,"LAB "+n+"     /     PYTHON",9,"X",copper)
    label(R,55,"companion/ch"+n+"/lab.ipynb",8.7,"M",teal,"right")
    link(url+"/blob/main/"+str(folder)+"/lab.ipynb",R-165,51,165,18)
    y=heading(topic[3:],73)
    intro,result,ask=[p.strip() for p in "\n".join(body).strip().split("\n\n")]
    y=para(intro,y,10.5,15.1)+10
    y=codeblock((folder/"example.py").read_text(),y)
    fit(result+"\n"+ask,y,584,10.55)
    line(L,601,R,601)
    label(L,612,"READING",8.4,"B",grey)
    for j,idx in enumerate(refs):
        x=L+58+j*31
        label(x,611,f"[{idx}]",9.6,"B",teal)
        link(f"ref{idx}",x,604,30,23)
    label(R,612,"EXERCISE ANSWER   /   NOTEBOOK",8.2,"B",teal,"right")
    link(url+"/blob/main/"+str(folder)+"/lab.ipynb",R-165,603,165,23)
    for j,(headingtext,filename,content) in enumerate(extra[i]):
        begin("work"+n+str(j),headingtext,head,1)
        label(L,55,"IMPLEMENTATION     /     "+filename,9.2,"B",copper)
        y=heading(headingtext,76)
        y=para(content[0],y,10.4,15)+11
        code=(folder/filename).read_text()
        if code.startswith("# "):code=code.split("\n",1)[1]
        if filename == "recipe_brier.py":
            code = code.split("terms = contributions")[0].rstrip()
        if i==26 and not j:code=code.split('print("capture')[0]+'print(compare(3))'
        y=codeblock(code,y,{3:270,5:313,8:270,9:278,12:270}.get(i,330))
        fit(content[1]+"\n> "+content[2],y,626,10.7)
    if i == 26:
        name,body=detail[i][-1]
        essay("memo",name,body,head,"Capstone    /    Conclusion")
    if i in seminar:
        begin("problems"+n,"Problems and solutions",head,1)
        y=heading("Problems and solutions")
        y=fit(seminar[i],y,531,11.2)
        rect(L,548,width,74,pale)
        label(L+12,558,"LAB "+n+"    /    CHECK YOUR RESULT",8.7,"B",teal)
        end=para((folder/"answer.md").read_text().strip(),576,9.5,13.1,L+12,width-24,"S")
        assert end<621,(page,end)
assert page+1==nextpage
for j,(name,body) in enumerate(course):
    essay("course" if not j else "course"+str(j),name,body,"Teaching guide   /   Project and assessment","Course project   /   "+str(j+1),int(j>0))
assert back==page+1
for j in range(2):
    begin("glossary" if not j else "glossary2","Glossary "+str(j+1),"Reference   /   Terms")
    y=heading("Glossary")
    for term,definition in rows("glossary")[11*j:11*j+11]:
        line(L,y,R,y)
        label(L,y+9,term,10.25,"B",teal,limit=108)
        end=para(definition,y+6,9.55,13.2,L+117,width-117,"S")
        assert end<=y+48,(term,end-y)
        y+=49
for j in range(ref_pages):
    begin("sources" if not j else "sources"+str(j),"Sources "+str(j+1),
          f"Reference   /   Reading list   /   {j+1} of {ref_pages}")
    y=heading("Sources and further reading")
    label(L,y,"Select a status for the evidence record or a title for the reading.",9.4,"S",grey)
    y+=24
    for key,name,source in sources[j*per_page:(j+1)*per_page]:
        idx=refnum[key]
        pdf.bookmarkPage("ref"+str(idx))
        line(L,y,R,y)
        label(L,y+9,f"[{idx}]",10,"B",copper)
        label(L,y+28,evidence[key],8.6,"B",teal)
        link(url+"/blob/main/REFERENCES.md#ref-"+key.lower(),L,y,52,54)
        end=para(name,y+6,9.6,12.5,L+55,width-55,"B",ink)
        assert end<=y+33,(key,end-y)
        shown = source if sw(source,"S",8.6) <= width-55 else source.split("/")[0]+"   /   Open reading"
        label(L+55,y+36,shown,8.6,"S",teal)
        link("https://"+source,L+55,y,width-55,52)
        y+=60
    label(L,608,"HOW TO READ THE EVIDENCE LABELS    /    PREFACE",8.4,"B",teal)
    link(evidence_guide,L,604,258,19)
for j in range(2):
    begin("index" if not j else "index2","Subject index "+str(j+1),
          f"Reference   /   Index   /   {j+1} of 2")
    y=heading("Subject index")
    label(L,y,"TOPIC",8,"B",grey)
    label(R,y,"CHAPTER START PAGES",8,"B",grey,"right")
    y+=21
    for key,nums in rows("index")[j*24:j*24+24]:
        line(L,y,R,y)
        label(L,y+4,key,10.1,"S",ink)
        for k,num in enumerate(reversed(nums.split(","))):
            xx=R-28*k
            label(xx,y+4,str(starts[int(num)]),9.35,"B",teal,"right")
            link("ch"+str(int(num)),xx-23,y,24,20)
        y+=21
    if j==0:
        label(R,623,"NEXT   /   G–Z",8.2,"B",teal,"right")
        link("index2",378,618,80,18)
    else:
        label(L,623,"RETURN TO CONTENTS",8.2,"B",teal)
        link("toc",L,618,120,18)
pdf.save()
print("Built",page,"pages")
