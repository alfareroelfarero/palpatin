#!/usr/bin/env python3
"""Deterministic, self-contained SVG plates for PALPATINE's scientific atlas.

Input: a catalogue array or {"figures": [...]}; writes ID.svg and ID-dark.svg.
Dependencies: Python standard library. No embedded raster, script, font or network
resource. Node and edge meanings come exclusively from input records. Direction
lanes are an adjacency view: the repeated endpoints are deliberate, preventing
crossing edges from obscuring labels or implying topological dependencies.
"""
from __future__ import annotations
import argparse, html, json, math, re, unicodedata
from pathlib import Path
from typing import Any

WIDTH=1200
PAD=40
INNER=WIDTH-2*PAD
FONT="Arial, Liberation Sans, DejaVu Sans, sans-serif"
MONO="DejaVu Sans Mono, Liberation Mono, monospace"
DATE="2026-12-29"
EPI={
    "FACT":("F","FACT","ФАКТ"),
    "INDIRECT_TRACE":("I","INDIRECT TRACE","КОСВЕННЫЙ СЛЕД"),
    "LOGICAL_RECONSTRUCTION":("R","RECONSTRUCTION","РЕКОНСТРУКЦИЯ"),
    "HYPOTHESIS":("H","HYPOTHESIS","ГИПОТЕЗА"),
    "UNKNOWN":("U","UNKNOWN","НЕИЗВЕСТНО"),
}
ORIGIN={
    "PUBLIC_SOURCE":("PS","PUBLIC SOURCE","ПУБЛИЧНЫЙ ИСТОЧНИК"),
    "VENDOR_PUBLIC":("VP","VENDOR PUBLIC","ПУБЛ. МАТЕРИАЛ ВЕНДОРА"),
    "RESEARCH_SYNTHESIS":("RS","RESEARCH SYNTHESIS","СИНТЕЗ ИССЛЕДОВАНИЯ"),
    "OWN_DESIGN":("OD","OWN DESIGN","СОБСТВЕННЫЙ ПРОЕКТ"),
    "MODEL_RESULT":("MR","MODEL RESULT","РЕЗУЛЬТАТ МОДЕЛИ"),
    "ILLUSTRATIVE":("EX","ILLUSTRATIVE","ИЛЛЮСТРАТИВНЫЙ ПРИМЕР"),
}
REVIEW={
    "REVIEWED_PUBLIC_CONTRACT":("V1","REVIEWED PUBLIC CONTRACT","ПРОВЕРЕННЫЙ ПУБЛИЧНЫЙ КОНТРАКТ"),
    "PROPOSED_SOURCE_CONTEXT":("V2","PROPOSED SOURCE CONTEXT","ПРЕДЛОЖЕННЫЙ КОНТЕКСТ ИСТОЧНИКА"),
    "MIXED_CONTEXT":("V3","MIXED CONTEXT","СМЕШАННЫЙ КОНТЕКСТ"),
    "HYPOTHESIS_UNCHANGED":("V4","HYPOTHESIS UNCHANGED","ГИПОТЕЗА БЕЗ ИЗМЕНЕНИЙ"),
    "UNKNOWN_UNCHANGED":("V5","UNKNOWN UNCHANGED","НЕИЗВЕСТНОЕ БЕЗ ИЗМЕНЕНИЙ"),
    "OWN_DESIGN_ONLY":("V6","OWN DESIGN ONLY","ТОЛЬКО СОБСТВЕННЫЙ ПРОЕКТ"),
    "MODEL_RESULT_BOUNDED":("V7","MODEL RESULT BOUNDED","ОГРАНИЧЕННЫЙ РЕЗУЛЬТАТ МОДЕЛИ"),
}
PALETTES={
    "light":dict(bg="#f5f8fc",paper="#ffffff",ink="#14263a",sub="#3f536a",rule="#b7c8d8",soft="#e8eff6",accent="#075c9f",edge="#627991",strong="#c7d7e5",
        colors=dict(FACT="#075c9f",INDIRECT_TRACE="#06766f",LOGICAL_RECONSTRUCTION="#735290",HYPOTHESIS="#9a4f09",UNKNOWN="#596577")),
    "dark":dict(bg="#111d2a",paper="#1a293a",ink="#edf6ff",sub="#bbcadc",rule="#526b82",soft="#23384c",accent="#94cefb",edge="#9cb2c8",strong="#37526b",
        colors=dict(FACT="#92cef9",INDIRECT_TRACE="#70dfd0",LOGICAL_RECONSTRUCTION="#d5b6ff",HYPOTHESIS="#ffbf76",UNKNOWN="#c3cfda")),
}

def esc(value:Any)->str:
    return html.escape(str(value),quote=True)

def line_width(s:str,size:float,weight:int=400,mono:bool=False)->float:
    """Conservative estimate, independent of host fonts. Used for wrapping only."""
    total=0.
    for c in s:
        if unicodedata.combining(c): continue
        if mono: k=.64
        elif c.isspace():k=.32
        elif c in "ilI|!.,:;'·’`":k=.32
        elif c in "mwMWЖШЩЮФжшщюф%&@":k=.99
        elif c.isupper():k=.78
        elif ord(c)>0x2ff and not ('А'<=c<='я' or c in 'Ёё'):k=.96
        else:k=.64
        total+=k
    return total*size*(1.025 if weight>=600 else 1)

def wrap(value:Any,width:float,size:float,weight:int=400,mono:bool=False)->list[str]:
    value=str(value or "").strip()
    if not value:return []
    out=[]
    for paragraph in value.splitlines():
        words=paragraph.split()
        curr=""
        for w in words:
            # split a single very long word (e.g. a source path), preserving every char
            chunks=[]
            while line_width(w,size,weight,mono)>width and len(w)>1:
                k=1
                while k<len(w) and line_width(w[:k+1],size,weight,mono)<=width:k+=1
                chunks.append(w[:k]);w=w[k:]
            if w:chunks.append(w)
            for i,ch in enumerate(chunks):
                test=(curr+" "+ch) if curr else ch
                if curr and (line_width(test,size,weight,mono)>width or i):
                    out.append(curr);curr=ch
                else:curr=test
        if curr:out.append(curr)
    return out

class SVG:
    def __init__(self,pal:dict):
        self.p=pal
        self.out=[]
    def add(self,s:str):
        self.out.append(s)
    def rect(self,x,y,w,h,fill,stroke="none",r=0,sw=1):
        self.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def line(self,x,y,x2,y2,stroke,sw=1,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{d}/>')
    def txt(self,x,y,text,size=18,fill=None,weight=400,mono=False,anchor="start"):
        text=esc(text)
        self.add(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{MONO if mono else FONT}" font-size="{size}" font-weight="{weight}" fill="{fill or self.p["ink"]}" text-anchor="{anchor}">{text}</text>')
    def block(self,x,y,value,width,size=18,fill=None,weight=400,mono=False,leading=None):
        leading=leading or size*1.35
        for line in wrap(value,width,size,weight,mono):
            self.txt(x,y+size,line,size,fill,weight,mono)
            y+=leading
        return y
    def arrow(self,x,y,x2,color,epistemic):
        dash={"UNKNOWN":"3 6","HYPOTHESIS":"9 5","INDIRECT_TRACE":"2 4","LOGICAL_RECONSTRUCTION":"11 4 2 4"}.get(epistemic)
        self.line(x,y,x2-13,y,color,2.4,dash)
        self.add(f'<path d="M{x2-13:.2f} {y-6:.2f} L{x2:.2f} {y:.2f} L{x2-13:.2f} {y+6:.2f}" fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    def finish(self,height,title,description):
        p=self.p
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{math.ceil(height)}" viewBox="0 0 {WIDTH} {math.ceil(height)}" role="img" aria-labelledby="title description">\n'
            f'<title id="title">{esc(title)}</title>\n<desc id="description">{esc(description)}</desc>\n'
            f'<rect x="0" y="0" width="{WIDTH}" height="{math.ceil(height)}" rx="14" fill="{p["bg"]}"/>\n'
            + "\n".join(self.out)+"\n</svg>\n")

def references(obj):
    return " · ".join(str(x) for x in obj.get("refs",[]) if x)

def tag_text(obj):
    base=f"{EPI[obj['epistemic']][0]} / {EPI[obj['epistemic']][1]}     [{ORIGIN[obj['origin']][0]}]"
    if obj.get("review_status"):base+=f"   S:{REVIEW[obj['review_status']][0]}"
    return base

def need_text(s,width,sz,weight=400,mono=False):
    return len(wrap(s,width,sz,weight,mono))*sz*1.35

def card_content(g:SVG,node,x,y,w,draw):
    p=g.p; yy=y+19; inset=20; tx=x+inset; tw=w-inset*2; color=p["colors"][node["epistemic"]]
    if draw:
        g.rect(x+1,y+1,w-2,5,color,r=2)
        g.txt(tx,yy+13,tag_text(node),13,color,700,True)
        g.txt(x+w-17,yy+13,node["id"],13,p["sub"],700,True,"end")
    yy+=30
    fields=[(node["label_en"],24,p["ink"],700,False),
            (node["label_ru"],19,p["ink"],600,False),
            (node.get("detail_en",""),17,p["sub"],400,False),
            (node.get("detail_ru",""),16,p["sub"],400,False),
            (("REF / "+references(node)) if references(node) else "",12,p["accent"],400,True)]
    for s,sz,col,wt,mono in fields:
        if not s:continue
        if draw:yy=g.block(tx,yy,s,tw,sz,col,wt,mono)
        else:yy+=need_text(s,tw,sz,wt,mono)
        yy+=6
    return yy-y+12

def cards(g,nodes,y):
    # A two-column register is robust even with bilingual technical labels.
    columns=2 if len(nodes)>1 else 1
    gap=14; w=(INNER-(columns-1)*gap)/columns
    for start in range(0,len(nodes),columns):
        row=nodes[start:start+columns]
        h=max(card_content(g,n,PAD,y,w,False) for n in row)
        for i,n in enumerate(row):
            x=PAD+i*(w+gap)
            g.rect(x,y,w,h,g.p["paper"],g.p["rule"],12,1)
            card_content(g,n,x,y,w,True)
        y+=h+gap
    return y

def directional(g:SVG,edges,nodes,y):
    if not edges:return y
    p=g.p;by_id={n["id"]:n for n in nodes}
    y=g.block(PAD,y,"DIRECTED RELATIONS / НАПРАВЛЕННЫЕ СВЯЗИ",INNER,17,p["accent"],700,True)+8
    for j,e in enumerate(edges,1):
        a,b=by_id[e["from"]],by_id[e["to"]];color=p["colors"][e["epistemic"]]
        endpoint_w=260; left=PAD+18; right=WIDTH-PAD-endpoint_w-18
        # The route label is between real source and target endpoints. Full edge
        # classification and refs are printed on a second row, no overlaps.
        a_text=f"{a['id']} • {a['label_en']}"; b_text=f"{b['id']} • {b['label_en']}"
        a_ru=a["label_ru"];b_ru=b["label_ru"]
        aw=endpoint_w-22
        ah=need_text(a_text,aw,16,700)+need_text(a_ru,aw,15)+12
        bh=need_text(b_text,aw,16,700)+need_text(b_ru,aw,15)+12
        middle=right-left-endpoint_w-30
        middle_x=left+endpoint_w+15
        label_en=e["label_en"];label_ru=e["label_ru"]
        mh=need_text(label_en,middle-16,16,700)+need_text(label_ru,middle-16,15)+28
        route_h=max(ah,bh,mh,72)
        details=tag_text(e)
        refs=("REF / "+references(e)) if references(e) else ""
        footer_h=need_text(refs,INNER-44,12,400,True)
        h=route_h+72+footer_h
        g.rect(PAD,y,INNER,h,p["paper"],p["rule"],10)
        g.rect(left,y+14,endpoint_w,route_h,p["soft"],"none",7)
        g.rect(right,y+14,endpoint_w,route_h,p["soft"],"none",7)
        yy=g.block(left+11,y+20,a_text,aw,16,p["ink"],700)
        g.block(left+11,yy+3,a_ru,aw,15,p["sub"])
        yy=g.block(right+11,y+20,b_text,aw,16,p["ink"],700)
        g.block(right+11,yy+3,b_ru,aw,15,p["sub"])
        yy=g.block(middle_x+8,y+18,label_en,middle-16,16,p["ink"],700)
        yy=g.block(middle_x+8,yy+2,label_ru,middle-16,15,p["sub"])
        g.arrow(middle_x+8,y+14+route_h-14,middle_x+middle-8,color,e["epistemic"])
        foot=y+14+route_h+18
        g.txt(PAD+18,foot+14,f"E{j:02d}",14,p["sub"],700,True)
        g.block(PAD+85,foot,details,INNER-100,14,color,700,True)
        if refs:g.block(PAD+18,foot+25,refs,INNER-36,12,p["accent"],400,True)
        y+=h+12
    return y

def adjacency_matrix(g:SVG,edges,nodes,y):
    """Precisely binds each edge code to row=source, column=target.
    Empty cells assert no relation in this plate, not nonexistence in reality.
    """
    if not edges:return y
    p=g.p; n=len(nodes); ids=[x["id"] for x in nodes]
    edge_cells={}
    for i,e in enumerate(edges,1):edge_cells.setdefault((e["from"],e["to"]),[]).append((i,e))
    label_w=168; cell_w=(INNER-label_w-24)/n
    row_h=max(58,max((len(v) for v in edge_cells.values()),default=1)*30+10)
    top=y+34; head_h=65; body_h=row_h*n
    g.txt(PAD,y+14,"DIRECTED ADJACENCY / МАТРИЦА СВЯЗЕЙ",15,p["accent"],700,True)
    g.rect(PAD,top,INNER,head_h+body_h+54,p["paper"],p["rule"],12)
    gx=PAD+12+label_w; gy=top+head_h
    g.txt(PAD+18,top+22,"FROM ↓ / ИЗ ↓",13,p["sub"],700,True)
    g.txt(PAD+18,top+43,"TO → / В →",13,p["sub"],700,True)
    def nodecode(node):
        code=f"{EPI[node['epistemic']][0]}/{ORIGIN[node['origin']][0]}"
        if node.get("review_status"):code+=f"/{REVIEW[node['review_status']][0]}"
        return code
    for i,node in enumerate(nodes):
        xx=gx+i*cell_w
        color=p["colors"][node["epistemic"]]
        g.rect(xx,top+6,cell_w-3,head_h-8,p["soft"],"none",5)
        g.txt(xx+(cell_w-3)/2,top+25,node["id"],13,p["ink"],700,True,"middle")
        g.txt(xx+(cell_w-3)/2,top+46,nodecode(node),12,color,700,True,"middle")
        yy=gy+i*row_h
        g.rect(PAD+12,yy+1,label_w-4,row_h-3,p["soft"],"none",5)
        g.txt(PAD+22,yy+23,node["id"],15,p["ink"],700,True)
        g.txt(PAD+22,yy+43,nodecode(node),12,color,700,True)
        for j,dst in enumerate(nodes):
            xx=gx+j*cell_w; rr=edge_cells.get((node["id"],dst["id"]),[])
            g.rect(xx,yy+1,cell_w-3,row_h-3,p["paper"] if rr else p["bg"],p["rule"],4,.6)
            for k,(num,e) in enumerate(rr):
                col=p["colors"][e["epistemic"]]
                ecode=f"{EPI[e['epistemic']][0]}/{ORIGIN[e['origin']][0]}"
                if e.get("review_status"):ecode+=f"/{REVIEW[e['review_status']][0]}"
                py=yy+8+k*30
                g.rect(xx+4,py,cell_w-11,28,p["soft"],col,5,1.1)
                g.txt(xx+(cell_w-3)/2,py+12,f"E{num:02d}",11,col,700,True,"middle")
                g.txt(xx+(cell_w-3)/2,py+24,ecode,11,col,700,True,"middle")
    g.txt(PAD+18,top+head_h+body_h+18,"ROW → COLUMN; EMPTY CELL = NO RELATION ASSERTED HERE.",12,p["sub"],400,True)
    g.txt(PAD+18,top+head_h+body_h+37,"СТРОКА → СТОЛБЕЦ; ПУСТАЯ ЯЧЕЙКА = СВЯЗЬ В ЭТОЙ СХЕМЕ НЕ ЗАЯВЛЕНА.",12,p["sub"],400,True)
    return top+head_h+body_h+74

def crossing_layout(nodes,edges):
    # Circular graph overview is used only if straight chords cannot cross.
    n=len(nodes)
    inds={x["id"]:i for i,x in enumerate(nodes)}
    for i,e in enumerate(edges):
        a,b=sorted((inds[e["from"]],inds[e["to"]]))
        for z in edges[i+1:]:
            c,d=sorted((inds[z["from"]],inds[z["to"]]))
            if len({a,b,c,d})<4:
                if a==c and b==d:return True
                continue
            if (a<c<b<d) or (c<a<d<b):return True
    return False

def graph_overview(g:SVG,edges,nodes,y):
    """Compact actual adjacency drawing; detailed labelled relation lanes follow.
    Node chips use the exact catalog IDs, not inferred intermediaries. Crossings
    are not junctions. Edge labels are positioned independently of line routing
    to avoid covering other edge labels or nodes.
    """
    if not edges:return y
    p=g.p; h=470; y0=y+36; cx=WIDTH/2; cy=y0+219
    g.txt(PAD,y+14,"RELATION MAP / КАРТА СВЯЗЕЙ",15,p["accent"],700,True)
    g.rect(PAD,y0,INNER,h,p["paper"],p["rule"],12)
    # Choose evenly spaced positions from the actual catalog sequence.
    # This geometric order does NOT assert the order of vendor topology.
    n=len(nodes); cw=146;ch=56; rx=430;ry=171
    if n==2:rx=360;ry=0
    pos={}
    for i,node in enumerate(nodes):
        angle=(-math.pi/2 if n>2 else math.pi)+2*math.pi*i/n
        pos[node["id"]]=(cx+rx*math.cos(angle),cy+ry*math.sin(angle))
    boxes=[(x-cw/2-4,yy-ch/2-4,cw+8,ch+8) for x,yy in pos.values()]
    edge_labels=[]; label_draw=[]
    def bbox_clear(b):
        x,yy,w,hh=b
        return (PAD+7<=x and x+w<=WIDTH-PAD-7 and y0+7<=yy and yy+hh<=y0+h-32
            and all(x+w+4<bx or bx+bw+4<x or yy+hh+4<by or by+bh+4<yy for bx,by,bw,bh in boxes+edge_labels))
    for j,e in enumerate(edges,1):
        xa,ya=pos[e["from"]];xb,yb=pos[e["to"]];dx=xb-xa;dy=yb-ya
        length=math.hypot(dx,dy)
        if not length:continue
        ux,uy=dx/length,dy/length
        # Intersect centre line with both rectangular chips, leaving the
        # marker outside each border and ensuring arrowheads do not bury text.
        t=min(cw/2/abs(ux) if ux else float("inf"),ch/2/abs(uy) if uy else float("inf"))
        x1=xa+(t+2)*ux; y1=ya+(t+2)*uy
        x2=xb-(t+4)*ux; y2=yb-(t+4)*uy
        color=p["colors"][e["epistemic"]]
        dash={"UNKNOWN":"3 6","HYPOTHESIS":"9 5","INDIRECT_TRACE":"2 4","LOGICAL_RECONSTRUCTION":"11 4 2 4"}.get(e["epistemic"])
        g.line(x1,y1,x2-9*ux,y2-9*uy,color,1.8,dash)
        nx,ny=-uy,ux
        g.add(f'<path d="M{x2-11*ux+5*nx:.2f} {y2-11*uy+5*ny:.2f} L{x2:.2f} {y2:.2f} L{x2-11*ux-5*nx:.2f} {y2-11*uy-5*ny:.2f}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
        code=f"E{j:02d} {EPI[e['epistemic']][0]}/{ORIGIN[e['origin']][0]}"
        if e.get("review_status"):code+=f"/{REVIEW[e['review_status']][0]}"
        w=max(98,line_width(code,12,700,True)+18); hh=24
        found=None; leader_anchor=None
        for frac in (.5,.38,.62,.27,.73,.18,.82):
            px=x1+(x2-x1)*frac;py=y1+(y2-y1)*frac
            for off in (13,-13,28,-28,43,-43,58,-58,78,-78):
                b=(px+nx*off-w/2,py+ny*off-hh/2,w,hh)
                if bbox_clear(b):
                    found=b;leader_anchor=(px,py);break
            if found:break
        if not found:
            # Fallback labelled perimeter slot, with explicit E-number
            # matching the relation table. Use empty corners before clipping.
            for yy in range(int(y0+10),int(y0+h-40),30):
                for xx in range(PAD+10,WIDTH-PAD-int(w)-10,100):
                    b=(xx,yy,w,hh)
                    if bbox_clear(b):found=b;leader_anchor=((x1+x2)/2,(y1+y2)/2);break
                if found:break
        if not found: raise ValueError(f"unable to place edge label {code}")
        edge_labels.append(found); label_draw.append((found,w,code,color,leader_anchor))
    for found,w,code,color,anchor in label_draw:
        if anchor:
            ax,ay=anchor; lx=found[0]+w/2;ly=found[1]+found[3]/2
            g.line(lx,ly,ax,ay,p["edge"],.9,"2 2")
            g.add(f'<circle cx="{ax:.2f}" cy="{ay:.2f}" r="2" fill="{color}"/>')
    for found,w,code,color,anchor in label_draw:
        g.rect(*found,p["paper"],p["rule"],5,.8)
        g.txt(found[0]+w/2,found[1]+16,code,12,color,700,True,"middle")
    for node in nodes:
        x,yy=pos[node["id"]];color=p["colors"][node["epistemic"]]
        g.rect(x-cw/2,yy-ch/2,cw,ch,p["soft"],color,8,1.6)
        g.txt(x,yy-5,node["id"],16,p["ink"],700,True,"middle")
        code=f"{EPI[node['epistemic']][0]}  ·  {ORIGIN[node['origin']][0]}"
        if node.get("review_status"):code+=f"  ·  {REVIEW[node['review_status']][0]}"
        g.txt(x,yy+17,code,12,color,700,True,"middle")
    g.txt(PAD+16,y0+h-14,"ARROWS ARE DECLARED RELATIONS; CROSSINGS ARE NOT JUNCTIONS / ПЕРЕСЕЧЕНИЯ НЕ ЯВЛЯЮТСЯ УЗЛАМИ",12,p["sub"],400,True)
    return y0+h+20

def bars(g,nodes,y):
    p=g.p; g.txt(PAD,y+16,"N / DENOMINATOR   ·   ZERO-BASED PERCENT SCALE",15,p["accent"],700,True); y+=34
    chart_x=PAD+495; chart_w=INNER-530
    for frac in [0,.25,.5,.75,1]:
        g.txt(chart_x+chart_w*frac,y+14,f"{int(frac*100)}%",13,p["sub"],400,False,"middle")
    y+=27
    for n in nodes:
        color=p["colors"][n["epistemic"]]
        v=float(n["value"]);d=float(n["denominator"]);frac=v/d
        num=f"{n['value']} / {n['denominator']}  ·  {frac*100:.2f}%"
        left_w=457
        row_h=max(need_text(n["label_en"],left_w,23,700)+need_text(n["label_ru"],left_w,18,600)+need_text(n.get("detail_en",""),left_w,16)+need_text(n.get("detail_ru",""),left_w,15)+66,132)
        refs="REF / "+references(n) if references(n) else ""
        foot_h=need_text(refs,INNER-36,12,400,True)+22 if refs else 10
        h=row_h+foot_h
        g.rect(PAD,y,INNER,h,p["paper"],p["rule"],10)
        g.txt(PAD+18,y+21,f"{n['id']}  ·  {tag_text(n)}",13,color,700,True)
        yy=g.block(PAD+18,y+32,n["label_en"],left_w,23,p["ink"],700)
        yy=g.block(PAD+18,yy+2,n["label_ru"],left_w,18,p["ink"],600)
        yy=g.block(PAD+18,yy+6,n.get("detail_en",""),left_w,16,p["sub"])
        yy=g.block(PAD+18,yy+3,n.get("detail_ru",""),left_w,15,p["sub"])
        bar_y=y+55
        g.rect(chart_x,bar_y,chart_w,34,p["soft"],p["rule"],4)
        if frac:g.rect(chart_x,bar_y,chart_w*frac,34,color,"none",4)
        for f in [0,.25,.5,.75,1]:
            g.line(chart_x+chart_w*f,bar_y-7,chart_x+chart_w*f,bar_y-1,p["edge"],1)
        if not frac:g.line(chart_x,bar_y,chart_x,bar_y+34,color,2)
        g.txt(chart_x,bar_y+58,num,18,p["ink"],600,True)
        if refs:g.block(PAD+18,y+row_h+4,refs,INNER-36,12,p["accent"],400,True)
        y+=h+12
    return y

def legend(g,y):
    p=g.p
    g.line(PAD,y,WIDTH-PAD,y,p["rule"],1.5);y+=17
    g.txt(PAD,y+15,"EPISTEMIC CODE / ТИП ЗНАНИЯ",15,p["accent"],700,True);y+=28
    col=INNER/5
    for i,(k,(short,en,ru)) in enumerate(EPI.items()):
        x=PAD+i*col
        g.rect(x,y,28,30,p["soft"],p["colors"][k],5,1.3)
        g.txt(x+14,y+20,short,16,p["colors"][k],700,True,"middle")
        g.block(x+36,y,en,col-42,13,p["ink"],700,True)
        g.block(x+36,y+20,ru,col-42,12,p["sub"],400)
    y+=62
    g.txt(PAD,y+15,"ORIGIN CODE / ПРОИСХОЖДЕНИЕ",15,p["accent"],700,True);y+=29
    col=INNER/3
    for i,(_, (short,en,ru)) in enumerate(ORIGIN.items()):
        x=PAD+(i%3)*col; yy=y+(i//3)*50
        g.rect(x,yy,40,30,p["soft"],p["rule"],5)
        g.txt(x+20,yy+20,short,13,p["ink"],700,True,"middle")
        g.block(x+50,yy,en,col-60,13,p["ink"],700,True)
        g.block(x+50,yy+20,ru,col-60,12,p["sub"])
    y+=110
    g.txt(PAD,y+15,"REVIEW STATUS / СТАТУС ПРОВЕРКИ",15,p["accent"],700,True);y+=29
    col=INNER/2
    for i,(_, (short,en,ru)) in enumerate(REVIEW.items()):
        x=PAD+(i%2)*col; yy=y+(i//2)*50
        g.rect(x,yy,40,30,p["soft"],p["rule"],5)
        g.txt(x+20,yy+20,short,13,p["ink"],700,True,"middle")
        g.block(x+50,yy,en,col-60,13,p["ink"],700,True)
        g.block(x+50,yy+20,ru,col-60,12,p["sub"])
    return y+202

def validate_spec(f):
    required=("id","category","title_en","title_ru","takeaway_en","takeaway_ru","scope","kind","refs","nodes","edges")
    for k in required:
        if k not in f:raise ValueError(f"{f.get('id','?')}: missing {k}")
    id=f["id"]
    if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*",id) is None:raise ValueError(f"unsafe id {id!r}")
    if f["kind"] not in ("flow","grid","bars"):raise ValueError(f"{id}: unsupported kind")
    if not isinstance(f["nodes"],list) or not f["nodes"]:raise ValueError(f"{id}: nodes required")
    if not isinstance(f["refs"],list) or not f["refs"]:raise ValueError(f"{id}: refs required")
    ids=set()
    for n in f["nodes"]:
        for k in ("id","label_en","label_ru","epistemic","origin","refs"):
            if k not in n:raise ValueError(f"{id} node: missing {k}")
        if n["id"] in ids:raise ValueError(f"{id}: duplicate node {n['id']}")
        ids.add(n["id"])
        if n["epistemic"] not in EPI or n["origin"] not in ORIGIN or not isinstance(n["refs"],list) or not n["refs"]:
            raise ValueError(f"{id}: bad node classification/ref {n['id']}")
        if n.get("review_status") and n["review_status"] not in REVIEW:raise ValueError(f"{id}: bad node review status")
        if f["kind"]=="bars":
            v=n.get("value");d=n.get("denominator")
            if (not isinstance(v,(int,float)) or isinstance(v,bool) or not isinstance(d,(int,float)) or isinstance(d,bool)
                or not math.isfinite(v) or not math.isfinite(d) or d<=0 or v<0 or v>d):
                raise ValueError(f"{id}: invalid bar ratio {n['id']}")
    if not isinstance(f["edges"],list):raise ValueError(f"{id}: edges must be list")
    for e in f["edges"]:
        for k in ("from","to","label_en","label_ru","epistemic","origin","refs"):
            if k not in e:raise ValueError(f"{id} edge: missing {k}")
        if e["from"] not in ids or e["to"] not in ids:raise ValueError(f"{id}: unresolved edge endpoint")
        if e["epistemic"] not in EPI or e["origin"] not in ORIGIN or not isinstance(e["refs"],list) or not e["refs"]:
            raise ValueError(f"{id}: bad edge classification/ref")
        if e.get("review_status") and e["review_status"] not in REVIEW:raise ValueError(f"{id}: bad edge review status")
    return f

def render(spec,theme):
    f=validate_spec(spec);p=PALETTES[theme];g=SVG(p)
    g.rect(PAD,30,6,37,p["accent"],r=3)
    g.txt(PAD+20,54,f"PALPATINE / ATLAS {f['id']}",15,p["accent"],700,True)
    # Right date label has a fixed independent horizontal slot.
    g.txt(WIDTH-PAD,54,DATE,14,p["sub"],400,True,"end")
    y=g.block(PAD,83,f["title_en"],INNER,39,p["ink"],700)+1
    y=g.block(PAD,y,f["title_ru"],INNER,28,p["ink"],600)+10
    y=g.block(PAD,y,str(f["category"]).upper(),INNER,14,p["accent"],700,True)+12
    g.line(PAD,y,WIDTH-PAD,y,p["rule"],1.5);y+=16
    if f["kind"]=="bars":
        y=bars(g,f["nodes"],y)
    else:
        if f["kind"]=="flow":
            if f["id"]=="G01" or crossing_layout(f["nodes"],f["edges"]):
                y=adjacency_matrix(g,f["edges"],f["nodes"],y)
            else:y=graph_overview(g,f["edges"],f["nodes"],y)
        g.txt(PAD,y+14,"NODE REGISTER / УЗЛЫ",15,p["accent"],700,True)
        y=cards(g,f["nodes"],y+28)
    y=directional(g,f["edges"],f["nodes"],y+8)
    y=legend(g,y+6)
    g.rect(PAD,y,INNER,4,p["accent"],r=2);y+=20
    g.txt(PAD,y+16,"READING / ВЫВОД",15,p["accent"],700,True);y+=30
    y=g.block(PAD,y,f["takeaway_en"],INNER,20,p["ink"],600)+5
    y=g.block(PAD,y,f["takeaway_ru"],INNER,19,p["ink"],600)+15
    y=g.block(PAD,y,"SCOPE / ГРАНИЦЫ",INNER,14,p["accent"],700,True)+4
    y=g.block(PAD,y,f["scope"],INNER,16,p["sub"])+12
    y=g.block(PAD,y,"REFERENCES / ССЫЛКИ",INNER,14,p["accent"],700,True)+4
    y=g.block(PAD,y,references(f),INNER,13,p["sub"],400,True)+28
    g.line(PAD,y,WIDTH-PAD,y,p["rule"],1);y+=22
    g.txt(PAD,y+12,"INDEPENDENT RESEARCH  ·  НЕЗАВИСИМОЕ ИССЛЕДОВАНИЕ",13,p["sub"],400,True)
    g.txt(WIDTH-PAD,y+12,f["id"],13,p["sub"],700,True,"end")
    desc=[
        f["title_en"],f["title_ru"],f["takeaway_en"],f["takeaway_ru"],f"Scope: {f['scope']}",
    ]
    for n in f["nodes"]:
        desc.append(f"{n['id']}: {n['label_en']} / {n['label_ru']}; {n.get('detail_en','')} / {n.get('detail_ru','')}; {n['epistemic']}; {n['origin']}; review status {n.get('review_status','not specified')}; references {references(n)}")
        if f["kind"]=="bars":desc[-1]+=f"; {n['value']} of {n['denominator']}"
    for e in f["edges"]:
        desc.append(f"{e['from']} → {e['to']}: {e['label_en']} / {e['label_ru']}; {e['epistemic']}; {e['origin']}; review status {e.get('review_status','not specified')}; references {references(e)}")
    desc.append("References: "+references(f))
    return g.finish(y+40,f"{f['id']} — {f['title_en']} / {f['title_ru']}",". ".join(desc))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    raw=json.loads(args.catalog.read_text("utf-8"))
    figures=raw if isinstance(raw,list) else raw["figures"]
    ids=[f["id"] for f in figures]
    if len(set(ids))!=len(ids):raise ValueError("duplicate exhibit IDs")
    # Render before writing; invalid input never creates partial output.
    result=[]
    for f in figures:
        for theme,suffix in (("light",""),("dark","-dark")):
            result.append((f["id"]+suffix+".svg",render(f,theme)))
    args.output.mkdir(parents=True,exist_ok=True)
    for name,value in result:
        (args.output/name).write_text(value,encoding="utf-8",newline="\n")
    print(f"Generated {len(result)} self-contained SVG plates for {len(figures)} exhibits")

if __name__=="__main__":
    main()
