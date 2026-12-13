"""Figures computed from the analytical examples in the graduate edition."""
from io import BytesIO
import numpy as np
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from reportlab.lib.utils import ImageReader

INK, RED, GREEN, FAINT = "#102A40", "#A93B11", "#006C69", "#DEE9E9"


def figure(chapter):
    fig = Figure(figsize=(6.5, 3.58), dpi=210, layout="constrained")
    ax = fig.subplots()
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=FAINT)
    ax.spines[["right", "top"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(INK)
    ax.tick_params(labelsize=10, colors=INK)
    series = [(GREEN, "-"), (RED, "--"), (INK, ":")]

    def curves(x, lines, location="best"):
        for (y, name), (color, style) in zip(lines, series):
            ax.plot(x, y, style, color=color, lw=2.2, label=name)
        ax.legend(loc=location, fontsize=9.4, frameon=False)

    if chapter == 2:
        ax.grid(False)
        for row, intervals in enumerate([[(5,10)],[(8,13)]]):
            for left,right in intervals:
                ax.barh(1-row,right-left,left=left,color=[GREEN,INK][row],height=.28)
                ax.text((left+right)/2,1-row,"visible",ha="center",va="center",color="white")
        for t in [6,9,11,14]:
            ax.axvline(t,color=RED,ls=":",lw=1.4,zorder=0)
        ax.set(yticks=[0,1],yticklabels=["Warehouse","Portal"],xticks=range(4,16),
               xlabel="Hours from origin    /    dotted lines mark forecasts",ylim=(-.6,1.6),xlim=(4,15))
        ax.annotate("Withdrawal",(10,1.17),xytext=(10,1.39),ha="center")
        ax.annotate("Correction arrives",(13,-.17),xytext=(13,-.43),ha="center")
    elif chapter == 4:
        x = np.linspace(.001,.1,150)
        curves(100*x,[(100*.9*x/(.9*x+(1-x)*(1-c)),f"{100*c:.0f}% specificity")
                      for c in (.95,.98,.99)],"lower right")
        ax.set(xlabel="Disease prevalence (%)",ylabel="Positive predictive value (%)",
               xlim=(0,10),ylim=(0,100))
    elif chapter == 5:
        x = np.linspace(0,36,200)
        curves(x,[(a/(a+b)*(1-np.exp(-(a+b)*x)),lab)
                  for a,b,lab in [(.03,.01,"Group 1    /    0.03 and 0.01"),
                                  (.04,.12,"Group 2    /    0.04 and 0.12")]],"upper left")
        ax.set(xlabel="Months from entry",ylabel="Cumulative relapse probability",
               xlim=(0,36),ylim=(0,.65))
    elif chapter == 7:
        x = np.arange(10,401)
        curves(x,[(np.sqrt(1/d+9/(x*d)),f"{d} donors") for d in (5,10)]+
               [(np.sqrt(10/(x*5)),"5 donors, ignoring correlation")])
        ax.set(xlabel="Cells per donor",ylabel="Standard error of the mean",
               xlim=(10,400),ylim=(0,.7))
    elif chapter == 8:
        x=np.linspace(0,1,120)
        curves(x,[(.04*x*x+.09*(1-x)**2+2*cov*x*(1-x),f"Covariance {cov:.2f}")
                  for cov in (.01,.04,-.02)])
        ax.set(xlabel="Weight on the first prediction",ylabel="Mean squared error",xlim=(0,1))
    elif chapter == 9:
        ax.remove()
        for a,sz,txt in zip(fig.subplots(1,3),[(30,10),(30,0),(26,10)],
                            ["Reference","Large only","Both detected"]):
            a.set_aspect("equal")
            a.set(xlim=(0,50),ylim=(0,55),xticks=[],yticks=[])
            a.set_title(txt,fontsize=11,color=INK)
            for (x,y,w,h),cut in zip([(10,3,30,30),(20,39,10,10)],sz):
                if cut:
                    # Area of the large component is exactly 700 in model B.
                    c = 700/30 if cut==26 else cut
                    a.add_patch(Rectangle((x,y),w,c,color=GREEN))
                a.add_patch(Rectangle((x,y),w,h,edgecolor=INK,facecolor="none",lw=1.5,ls="--"))
            a.axis("off")
    elif chapter == 10:
        x=np.arange(1,1801)
        curves(x,[(100*np.cumprod(1-k/(10001-x)),f"{k} positive tiles")
                  for k in (20,5,50)])
        ax.set(xlabel="Tiles sampled without replacement",ylabel="Chance of missing every focus (%)",
               xlim=(0,1800),ylim=(0,101))
    elif chapter == 12:
        x=np.linspace(-.4,.4,181)
        curves(x,[(1/(1+np.exp(-x/t)),f"T = {t}") for t in (.1,.05,.3)],"upper left")
        ax.set(xlabel="Matched similarity minus competing similarity",ylabel="Probability assigned to match",
               xlim=(-.4,.4),ylim=(0,1))
    elif chapter == 14:
        x = np.arange(0,251)
        ax.plot(x,8*480/((92+x)*20),color=GREEN,lw=2.5)
        ax.axhline(1,color=INK,linestyle="--")
        ax.scatter([0,100],[8*480/(92*20),1],color=RED,s=40,zorder=5)
        ax.set(xlabel="Additional reports of other events for the focal product",
               ylabel="Reporting odds ratio",ylim=(.4,2.3))
    elif chapter == 18:
        x=np.linspace(0,1,201)
        curves(x,[(100*(.1+.4*x),"A, standardized"),(100*(.05+.35*x),"B, standardized")],
               "upper left")
        ax.scatter([.2,.8],[18,33],color=[GREEN,RED],s=44)
        ax.set(xlabel="Fraction of the target population in the higher-risk stratum",
               ylabel="Event risk (%)",ylim=(0,54),xlim=(0,1))
    elif chapter == 21:
        x=np.arange(1,101)
        curves(x,[(q**x,f"{q*100:g}% on time per shard") for q in (.99,.98,.999)],"lower left")
        ax.set(xlabel="Number of independent required shards",ylabel="Probability all finish on time",
               ylim=(0,1.04),xlim=(1,100))
    elif chapter == 24:
        x=np.arange(11)
        results=[]
        for steps in [1,2,6]:
            w=[0.]
            for _ in range(10):
                a=b=w[-1]
                for _ in range(steps):
                    a -= .2*a
                    b -= .8*(b-2)
                w.append((a+b)/2)
            results.append((w,f"{steps} local step"+("s" if steps>1 else "")))
        curves(x,results,"lower right")
        ax.axhline(1.6,color=INK,ls="-.",lw=1)
        ax.set(xlabel="Completed communication rounds",ylabel="Global parameter",ylim=(0,1.75))
    elif chapter == 26:
        pos=np.arange(4)
        totals=[95,85,85,455]
        events=[40,51,22,68]
        ax.barh(pos,totals,color=FAINT)
        ax.barh(pos,events,color=GREEN)
        for j,(e,t) in enumerate(zip(events,totals)):
            ax.text(t+6,j,f"{e} / {t}",va="center",size=9.7)
        ax.set(yticks=pos,yticklabels=["Both","Model only","Baseline only","Neither"],
               xlabel="Episodes    /    darker segment shows observed events",xlim=(0,560))
        ax.invert_yaxis()
    else:
        raise ValueError(chapter)
    stream=BytesIO()
    fig.savefig(stream,format="png",dpi=210)
    stream.seek(0)
    return ImageReader(stream)
