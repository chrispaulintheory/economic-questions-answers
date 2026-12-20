"""Render paper-only tables and vector figures from the frozen 019 outputs."""
from pathlib import Path
import csv
import math
import importlib.util
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data"
def read(name):
    with (DATA / (name + ".csv")).open() as stream:
        return list(csv.DictReader(stream))

annual = {int(r["year"]): r for r in read("annual")}
def growth(year, series):
    return 100 * math.log(float(annual[year][series]) / float(annual[year-1][series]))

def table(name, columns, headings, rows):
    tex = [r"\begin{tabular}{" + columns + "}", r"\toprule",
           " & ".join(headings) + r"\\", r"\midrule"]
    tex += [" & ".join(map(str, row)) + r"\\" for row in rows]
    tex += [r"\bottomrule", r"\end{tabular}"]
    (ROOT / "tables" / (name + ".tex")).write_text("\n".join(tex) + "\n")

# Existing rational model: seven first-week calls, no grid or journal rewrite.
spec = importlib.util.spec_from_file_location("money_model", ROOT.parent / "verification/python/model.py")
model = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(model)
rows = []
for label, op in [("Unchanged", "none"), ("Fed buys bank bill", "bank"),
                  ("Fed buys household bill", "seller"), ("Fiscal transfer", "transfer"),
                  ("Treasury purchase", "purchase"), ("New bank loan", "loan"),
                  ("Capacity loss", "supply")]:
    r = model.run(op)[1]
    rows.append([label, *[str(r[k]) for k in ("base", "money", "private", "spent", "output")], f"{float(r['price']):.3f}"])
table("operations", "lrrrrrr", ["Operation", "Base", "Deposits", "Private NFA", "Spending", "Output", "Price"], rows)
table("us", "rrrrrrrr", ["Year", "Base", "Demand dep.", "M2", "Nom. GDP", "Real GDP", "Defl.", "CPI"],
      [[yr, *[f"{growth(yr,k):.2f}" for k in ("BOGMBASE","DEMDEPSL","M2SL","GDP","GDPC1","implicit","CPIAUCSL")]]
       for yr in [2007,2008,2009,2010,2011,2012,2013,2019,2020,2021,2022,2023,2024]])
spells = read("prices-spells")
def fmt(s):
    return f"{float(s):.2f}" if s else "--"
# Two short panels in one table prevent a tall float.
half = (len(spells)+1)//2
def spell_fields(r):
    return [r["iso"], f"{r['start']}--{r['end']}", fmt(r["excess"]), fmt(r["p"])]
table("spells", "llrr@{\\qquad}llrr",
      ["ISO", "Years", "$m-y$", "$p$", "ISO", "Years", "$m-y$", "$p$"],
      [spell_fields(r) + (spell_fields(spells[i+half]) if i+half < len(spells) else [""]*4)
       for i,r in enumerate(spells[:half])])

ink=HexColor("#202124")
grid=HexColor("#dadde1")
blue=HexColor("#214c73")
orange=HexColor("#a44b17")
gray=HexColor("#53565a")
def label(c,x,y,s,align="left",size=9,bold=False):
    c.setFillColor(ink)
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    {"left":c.drawString,"right":c.drawRightString,"center":c.drawCentredString}[align](x,y,s)
def axes(c, rect, xlim, ylim, xt, yt):
    x0,y0,w,h=rect
    def X(v): return x0+(v-xlim[0])*w/(xlim[1]-xlim[0])
    def Y(v): return y0+(v-ylim[0])*h/(ylim[1]-ylim[0])
    for v in yt:
        c.setStrokeColor(gray if v==0 else grid)
        c.setLineWidth(.6 if v==0 else .35)
        c.line(x0,Y(v),x0+w,Y(v))
        label(c,x0-6,Y(v)-3,str(v),"right",8)
    c.setStrokeColor(ink); c.setLineWidth(.6)
    c.line(x0,y0,x0,y0+h); c.line(x0,y0,x0+w,y0)
    for v in xt:
        c.line(X(v),y0,X(v),y0-3)
        label(c,X(v),y0-14,str(v),"center",8)
    return X,Y

c=canvas.Canvas(str(ROOT/"figures/us-crises.pdf"),pagesize=(510,236))
c.setTitle("US monetary growth, nominal GDP and CPI")
series=[("M2SL","M2",blue,()),("GDP","Nominal GDP",gray,(5,2)),("CPIAUCSL","CPI",orange,(1.4,2))]
for start,end,x0 in [(2007,2013,39),(2019,2024,299)]:
    X,Y=axes(c,(x0,42,188,151),(start,end),(-5,20),range(start,end+1),range(-5,21,5))
    label(c,x0,205,f"{start}–{end}",bold=True,size=10)
    for key,_,color,dash in series:
        c.setStrokeColor(color); c.setLineWidth(1.5); c.setDash(dash)
        path=c.beginPath()
        for i,t in enumerate(range(start,end+1)):
            (path.moveTo if i==0 else path.lineTo)(X(t),Y(growth(t,key)))
        c.drawPath(path); c.setDash()
        c.setFillColor(color)
        for t in range(start,end+1):
            c.circle(X(t),Y(growth(t,key)),1.5,fill=1,stroke=0)
    label(c,x0,219,"Annual log points",size=8)
for x,(_,name,color,dash) in zip([110,220,360],series):
    c.setStrokeColor(color); c.setLineWidth(1.5); c.setDash(dash); c.line(x,17,x+20,17); c.setDash()
    label(c,x+25,14,name,size=9)
c.showPage(); c.save()

c=canvas.Canvas(str(ROOT/"figures/price-spells.pdf"),pagesize=(410,300))
c.setTitle("Complete high-inflation episodes")
X,Y=axes(c,(53,48,331,224),(-15,185),(0,185),[0,40,80,120,160],[0,40,80,120,160])
c.setStrokeColor(gray); c.setDash(4,3); c.setLineWidth(.9); c.line(X(0),Y(0),X(185),Y(185)); c.setDash()
for r in spells:
    if not r["gap"]:
        continue
    x,p=float(r["excess"]),float(r["p"])
    exceptional=r["iso"]=="ECU" and r["start"]=="1997"
    c.setFillColor(orange if exceptional else blue)
    c.circle(X(x),Y(p),3.1,fill=1,stroke=0)
    if exceptional:
        c.setStrokeColor(orange); c.setLineWidth(.6)
        c.line(X(x),Y(p)+4,X(x),Y(p)+20)
        label(c,X(x)+3,Y(p)+23,"ECU 1997–2001",size=8)
label(c,218,14,"Broad money growth less real GDP growth (log points/year)","center",9)
label(c,53,285,"CPI inflation (log points/year)",size=9)
c.showPage(); c.save()
