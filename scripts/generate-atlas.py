#!/usr/bin/env python3
"""Deterministic, editable SVG schematics for the PALPATINE public research atlas.
No external packages. Each diagram has a documented scope and source IDs.
Run from any directory: python3 scripts/generate-atlas.py
"""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "atlas"
OUT.mkdir(parents=True, exist_ok=True)
W = 1200
INK = "#162333"
MUTED = "#536477"
LINE = "#AAB6C3"
BG = "#F5F7FA"
WHITE = "#FFFFFF"
PALETTE = {
    "O": ("#E7F2FC", "#2061A8", "PUBLIC OBSERVATION"),
    "H": ("#FFF0D8", "#936009", "HYPOTHESIS"),
    "U": ("#EDF0F3", "#5C6978", "UNKNOWN"),
    "M": ("#E5F4EE", "#156A52", "REFERENCE MODEL"),
    "N": ("#FFFFFF", "#5C6978", "ANALYTICAL LABEL"),
}
records = []

class Diagram:
    def __init__(self, no, slug, title, lead, height, scope, refs, alt=None, keys=("O","H","U","M")):
        alt = alt or lead
        self.no, self.slug, self.height, self.scope = no, slug, height, scope
        self.refs, self.alt, self.keys, self.title = refs, alt, keys, title
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" role="img" aria-labelledby="title description">',
            f'<title id="title">{escape(title)}</title><desc id="description">{escape(alt)}. {escape(scope)}.</desc>',
            '<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L9 5 L0 10 Z" fill="#62748A"/></marker><marker id="bluearrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L9 5 L0 10 Z" fill="#2061A8"/></marker></defs>',
            f'<rect width="{W}" height="{height}" rx="16" fill="{BG}"/>',
            f'<rect x="0" y="0" width="{W}" height="8" fill="#2061A8"/>',
        ]
        self.text(44,37,f"PALPATINE / ARCHITECTURAL ATLAS / {no:02}",14,weight=700,color=MUTED,spacing=1.5)
        self.text(44,80,title,34,weight=700)
        self.text(44,111,lead,17,color=MUTED)
        self.line(44,129,1156,129,color="#CCD5DE",width=1)
    def add(self,s): self.parts.append(s)
    def text(self,x,y,s,size=20,weight=400,color=INK,anchor="start",spacing=0):
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" fill="{color}">{escape(s)}</text>')
    def line(self,x,y,x2,y2,color=LINE,width=2,dash=False):
        self.add(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" {"stroke-dasharray=\"7 6\"" if dash else ""}/>')
    def rect(self,x,y,w,h,fill=WHITE,stroke=LINE,r=11,dash=False,width=1.5):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {"stroke-dasharray=\"7 5\"" if dash else ""}/>')
    def node(self,x,y,w,h,title,sub="",status="H",tag=None):
        fill,stroke,_=PALETTE[status]
        self.rect(x,y,w,h,fill,stroke,dash=status=="U",width=1.8)
        # Exactly positioned text; all text remains editable.
        label=tag or status
        if status!="N": self.text(x+13,y+20,label,12,700,stroke,spacing=.5)
        titles=title.split("|"); subtitles=sub.split("|") if sub else []
        step=24
        content=(len(titles)-1)*step+len(subtitles)*20
        top=y+(h-content)/2+7+(7 if status!="N" else 0)
        for i,t in enumerate(titles): self.text(x+w/2,top+i*step,t,21,700,anchor="middle")
        for i,t in enumerate(subtitles): self.text(x+w/2,top+(len(titles)-1)*step+26+i*20,t,15,color=MUTED,anchor="middle")
    def arrow(self,points,dash=False,color="#62748A",label=None,labelpos=None):
        d="M"+" L".join(f"{x} {y}" for x,y in points)
        marker="bluearrow" if color=="#2061A8" else "arrow"
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.4" stroke-linejoin="round" {"stroke-dasharray=\"7 6\"" if dash else ""} marker-end="url(#{marker})"/>')
        if label and labelpos: self.text(*labelpos,label,14,700,MUTED,anchor="middle")
    def note(self,x,y,w,h,head,body,status="N"):
        fill,stroke,_=PALETTE[status]; self.rect(x,y,w,h,fill,stroke,dash=status=="U")
        self.text(x+16,y+(25 if h>=70 else (20 if body else h/2+6)),head,17,700,stroke)
        if body:
            for i,t in enumerate(body.split("|")): self.text(x+16,y+(51 if h>=70 else 40)+i*21,t,16,color=INK)
    def label(self,x,y,s): self.text(x,y,s,15,700,MUTED,spacing=.7)
    def finish(self):
        y=self.height-76
        self.line(44,y-10,1156,y-10,color="#CCD5DE",width=1)
        x=45
        for key in self.keys:
            fill,stroke,label=PALETTE[key]
            self.rect(x,y+3,17,17,fill,stroke,r=3,dash=key=="U",width=1.3)
            self.text(x+25,y+17,label,12,700,color=stroke)
            x+=25+len(label)*8+28
        self.text(45,self.height-26,self.scope,13,color=MUTED)
        self.add('</svg>')
        filename=f"{self.no:02}-{self.slug}.svg"
        (OUT/filename).write_text("\n".join(self.parts)+"\n",encoding="utf-8")
        records.append(dict(number=self.no,file=filename,title=self.title,alt=self.alt,scope=self.scope,references=self.refs))

# 01 | System view: an explicitly hypothetical, not vendor, topology.
d=Diagram(1,"system-map","From the world to governed action","A single reading model of the platform — not a discovered deployment topology.",740,
          "Conceptual reconstruction · C-001, C-004, C-015, C-017, C-023 · O-001–O-003 constrain only public interfaces.",
          ["C-001","C-004","C-015","C-017","C-023","O-001","O-002","O-003"],"A loop from external world through data, semantic mapping, ontology, decisions, actions and outcome.")
xs=[48,330,612,894]; w=258; y=164; h=112
for x,(t,s) in zip(xs,[("External world","Sources and events"),("Connectivity","Ingest / observe"),("Data & compute","Persist / transform"),("Semantic mapping","Resolve / classify")]): d.node(x,y,w,h,t,s)
for x in xs[:-1]:d.arrow([(x+w,y+56),(x+282,y+56)])
d.node(894,326,w,115,"Operational|ontology","Objects / links / actions","H")
d.arrow([(1023,276),(1023,326)])
for x,t,s in [(612,"Query & authority","Visible state"),(330,"Human / agent","Decision proposal"),(48,"Governed action","Effect / outcome")]:d.node(x,326,w,115,t,s)
for x in [894,612,330]:d.arrow([(x,383),(x-24,383)])
d.arrow([(48,383),(30,383),(30,220),(48,220)],dash=True)
d.note(48,471,1104,74,"CROSS-CUTTING CONCERNS — analytical decomposition","Identity & permissions  ·  versions & lineage  ·  execution & delivery  ·  retention & reconciliation","H")
d.note(48,558,1104,76,"PUBLIC ANCHORS  O-001 / O-002 / O-003","Ontology concepts, Funnel indexing and pro-code agent interfaces are documented; the complete topology is not.","O")
d.finish()

# 02 | Four coupled conceptual graphs.
d=Diagram(2,"four-graphs","Four coupled graphs","One resource can participate in several graphs; no claim of four physical graph databases.",700,
          "Analytical reconstruction · C-002, C-018 · O-001 is a related public contract, not proof of graph stores.",
          ["C-002","C-018","O-001"],"Four conceptual graphs connected by shared resource identity and a version lattice.")
d.node(48,156,382,146,"Resource graph","Identity · ownership|Projects · datasets · models")
d.node(770,156,382,146,"Operational graph","Object types · links|Actions · Functions")
d.node(48,348,382,146,"Dependency graph","Lineage · mapping · build|Release · retention")
d.node(770,348,382,146,"Execution graph","Query · agent trace|Decision · effect")
d.node(474,252,252,146,"Shared identity|& versions","Analytical coupling","H")
for a,b in [([(430,230),(450,230),(450,300),(474,300)],0), ([(770,230),(750,230),(750,300),(726,300)],0), ([(430,420),(450,420),(450,350),(474,350)],0), ([(770,420),(750,420),(750,350),(726,350)],0)]: d.arrow(a,dash=True)
d.note(48,528,1104,76,"READING RULE","A version lattice is an abstraction for independently advancing resources, not a literal common storage engine.","H")
d.finish()

# 03 | Five loops.
d=Diagram(3,"control-loops","Five coupled control loops","Feedback is the key idea. Each row is a proposed analytical loop, not an observed service chain.",906,
          "Conceptual synthesis · C-003, C-019–C-022 · O-001, O-004, O-005 bound related published behavior.",
          ["C-003","C-019","C-020","C-021","C-022","O-001","O-004","O-005"],"Five rows show operational, software-delivery, organizational learning, edge reconciliation and lifecycle loops.",keys=("H","O","U"))
rows=[
 ("01  Operational", ["World / state","Governed|observation","Decision|& action","Outcome"]),
 ("02  Delivery", ["Code / config","Build|& artifact","Release|& deploy","Report /|reconcile"]),
 ("03  Learning", ["Deployment|experience","Reusable|primitive","Release","Next|deployment"]),
 ("04  Edge", ["Local subset","Offline action","Reconnect","Reconcile"]),
 ("05  Lifecycle", ["Create / use","Lineage","Retain /|delete","Acknowledge"]),
]
for i,(label,nodes) in enumerate(rows):
 yy=156+i*133; d.label(48,yy+22,label.upper())
 for j,t in enumerate(nodes):
    x=48+j*282; d.node(x,yy+34,250,76,t, status="H")
    if j<3:d.arrow([(x+250,yy+72),(x+282,yy+72)])
 d.arrow([(1020,yy+110),(1020,yy+120),(174,yy+120),(174,yy+110)],dash=True)
d.finish()

# 04 | Published ontology concepts / inference boundary.
d=Diagram(4,"ontology","Ontology: public boundary vs reconstruction","Published concepts are shown in blue; inferred physical arrangements are shown in amber.",718,
          "O-001 describes language, engine and tooling; O-002 describes OSv2 indexing. Private engine topology remains unknown.",
          ["O-001","O-002","C-004","C-005","C-006","C-007","U-01","U-04"])
d.label(48,156,"OBSERVED PUBLIC CONCEPTS  /  O-001")
for x,t,s in [(48,"Data","Semantic inputs"),(330,"Logic","Functions"),(612,"Actions","Operations"),(894,"Security","Permission scope")]:d.node(x,172,258,94,t,s,"O")
d.node(48,302,1104,96,"Ontology language · engine · toolchain","Published conceptual distinction; no private topology implied","O")
for x in xs:d.arrow([(x+129,266),(x+129,302)],color="#2061A8")
d.label(48,433,"PROPOSED PHYSICAL READING  /  C-004–C-007")
d.node(48,450,340,104,"Logical semantics","Types / mappings","H")
d.node(430,450,340,104,"Materialization","Versioned representations","H")
d.node(812,450,340,104,"Physical state","Engine and atomicity unresolved","U")
d.arrow([(388,502),(430,502)],dash=True); d.arrow([(770,502),(812,502)],dash=True)
d.note(48,576,1104,52,"Boundary","An architectural concept does not identify a database, transaction protocol or hidden engine.","N")
d.finish()

# 05 | Indexing.
d=Diagram(5,"indexing","OSv2 and Funnel indexing","Documented orchestration, then a clearly separate set of candidate mechanisms.",752,
          "O-002 · C-006–C-009 · U-01, U-02, U-04. The replacement and crash semantics are unverified.",
          ["O-002","C-006","C-007","C-008","C-009","U-01","U-02","U-04"])
d.label(48,156,"PUBLISHED INDEXING INTERFACE  /  O-002")
d.node(48,174,320,110,"Batch pipeline","Documented","O")
d.node(440,174,320,110,"Streaming pipeline","Documented","O")
d.node(832,174,320,110,"Direct datasource","Alternative for writes","O")
d.node(48,320,712,100,"Object Data Funnel","Pipeline orchestration","O")
d.arrow([(208,320),(208,284)],color="#2061A8");d.arrow([(600,320),(600,284)],color="#2061A8")
d.node(832,320,320,100,"Ontology updates","Documented options","O")
d.arrow([(760,370),(832,370)],color="#2061A8");d.arrow([(992,284),(992,320)],color="#2061A8")
d.label(48,451,"COMPETING INTERNAL MECHANISMS  /  C-009")
d.node(48,471,340,106,"Active / replacement","Version-scoped cutover","H")
d.node(430,471,340,106,"Scoped routing","Alternative transition","H")
d.node(812,471,340,106,"Crash / ACK boundary","Highbury internals unknown","U")
d.note(48,597,1104,58,"Discriminator","Look for versioned public recovery and transition contracts; don't infer an engine from its name.","N")
d.finish()

# 06 | Agent.
d=Diagram(6,"agent-decision","The agent inside the operational system","Public pro-code agent interface, distinct from the reconstructed decision and execution path.",784,
          "O-003, O-001 · C-015–C-017, C-024 · U-05–U-07. No private prompt, memory or routing implementation established.",
          ["O-003","O-001","C-015","C-016","C-017","C-024","U-05","U-06","U-07"])
d.label(48,156,"DOCUMENTED PRO-CODE AGENT BOUNDARY  /  O-003")
for x,t,s in [(48,"Foundry function","Published code"),(330,"Ontology binding","Typed resource access"),(612,"Tool config","Declared tools"),(894,"Scoped auth","Permission binding")]:d.node(x,172,258,106,t,s,"O")
d.note(48,298,1104,59,"Research reading","These are related public interface concepts, not an asserted internal order of execution.","N")
d.label(48,388,"PROPOSED DECISION PATH")
for x,t,s in [(48,"Read context","Authorized state"),(330,"Propose","Model / reasoning"),(612,"Evaluate / gate","Authority & constraints"),(894,"Effect / trace","Action and outcome")]:d.node(x,407,258,109,t,s)
for x in xs[:-1]:d.arrow([(x+258,461),(x+282,461)],dash=True)
d.label(48,550,"UNRESOLVED GENERIC MECHANISMS")
for x,t,s in [(48,"Context compiler","Truncation / ranking"),(430,"Model router","Selection / fallback"),(812,"Memory","Write / decay / scope")]:d.node(x,566,340,100,t,s,"U")
d.finish()

# 07 | Apollo public loop; constraints not universal desired version.
d=Diagram(7,"delivery","Apollo: delivery and observed state","Published Hub/Spoke relationship, with explicit limits on undocumented transaction semantics.",692,
          "O-004 supports the documented Hub/Spoke interaction. C-019, U-10 concern inferred delivery and rollback machinery.",
          ["O-004","C-019","U-10"])
d.node(48,170,350,108,"Release catalog","Releases / channels","O")
d.node(802,170,350,108,"Environment constraints","Permitted configuration","O")
d.node(449,320,302,112,"Hub","Orchestration / Plans","O")
d.arrow([(223,278),(223,304),(550,304),(550,320)],color="#2061A8")
d.arrow([(977,278),(977,304),(650,304),(650,320)],color="#2061A8")
d.node(449,483,302,104,"Spoke control plane","Execute / report state","O")
d.arrow([(520,432),(520,483)],color="#2061A8",label="Plans",labelpos=(476,458))
d.arrow([(680,483),(680,432)],color="#2061A8",label="Reports",labelpos=(730,458))
d.note(48,350,350,126,"Not one global version","Constraints and observed|state inform choices; no|universal target required.","O")
d.note(802,350,350,126,"U-10  /  UNKNOWN","Store internals and exact|rollback transaction|semantics remain unknown.","U")
d.finish()

# 08 | Peering/edge.
d=Diagram(8,"peering-edge","Peering is not proof of offline merge","Public cross-enrollment synchronization versus a separate candidate offline model.",718,
          "O-005 describes cross-enrollment peering. C-020, U-09 concern unverified local storage and conflict resolution.",
          ["O-005","C-020","U-09"])
d.label(48,156,"DOCUMENTED CROSS-ENROLLMENT PEERING  /  O-005")
for x,t,s in [(48,"Enrollment A","Object / link types"),(430,"Peer connection","RID translation / mapping"),(812,"Enrollment B","Mapped objects / links")]:d.node(x,175,340,116,t,s,"O")
d.arrow([(388,233),(430,233)],color="#2061A8");d.arrow([(770,233),(812,233)],color="#2061A8")
d.label(48,340,"CANDIDATE OFFLINE CONTROL LOOP  /  C-020")
for x,t,s in [(48,"Local subset","Versioned state"),(330,"Offline action","Tentative effect"),(612,"Reconnect","Delta or replay"),(894,"Reconcile","Conflict outcome")]:d.node(x,356,258,108,t,s,"H")
for x in xs[:-1]:d.arrow([(x+258,410),(x+282,410)],dash=True)
d.node(48,504,1104,104,"UNKNOWN: local merge algorithm","Server authority, peer merge, or version conflict with explicit manual review","U")
d.finish()

# 09 | Policy model.
d=Diagram(9,"authority","Authority is not model confidence","A proposed safety boundary: read, propose, validate and dispatch are distinct roles.",744,
          "O-001 and O-003 establish published security/scoped permissions. Enforcement chain is PALPATINE's reference abstraction.",
          ["O-001","O-003","C-017","C-023"],keys=("O","M","U"))
d.node(48,159,512,100,"Ontology security","Published concept / O-001","O")
d.node(640,159,512,100,"Scoped agent authentication","Published concept / O-003","O")
d.label(48,296,"INDEPENDENT REFERENCE DESIGN  /  NOT VENDOR IMPLEMENTATION")
for x,t,s in [(48,"Read authorized","Observe"),(330,"Propose intent","No implicit authority"),(612,"Evaluate guards","Policy / validity"),(894,"Dispatch effect","Idempotent control")]:d.node(x,315,258,114,t,s,"M")
for x in xs[:-1]:d.arrow([(x+258,372),(x+282,372)])
d.node(612,481,258,91,"Reject / hold","Unknown or denied","M")
d.arrow([(741,429),(741,481)],dash=True)
d.note(48,592,1104,47,"Boundary","A plausible guard model does not establish Palantir's private policy engine or transaction semantics.","N")
d.finish()

# 10 | EWTAR methodology.
d=Diagram(10,"ewtar","EWTAR: investigation as a closed loop","Evidence-Weighted Temporal Architectural Reconstruction.",730,
          "PALPATINE method · statuses are not probabilities. Only scope-matched direct evidence can establish a factual claim.",
          ["C-001","C-009","U-02"],keys=("O","H","U","M"))
for x,t,s,k in [(48,"Collect traces","Public sources","M"),(330,"Audit provenance","Version / independence","M"),(612,"Record observation","Scoped published fact","O"),(894,"Propose alternatives","Abductive inference","H")]:d.node(x,162,258,112,t,s,k)
for x in xs[:-1]:d.arrow([(x+258,218),(x+282,218)])
for x,t,s,k in [(894,"Predict differences","Discriminating evidence","H"),(612,"Search & test","Positive / negative","M"),(330,"Compare outcomes","Contradiction / support","M"),(48,"Update register","Retain / reject / revise","M")]:d.node(x,328,258,112,t,s,k)
d.arrow([(1023,274),(1023,328)])
for x in [894,612,330]:d.arrow([(x,384),(x-24,384)])
d.arrow([(48,384),(30,384),(30,218),(48,218)],dash=True)
d.note(48,479,532,125,"Do not collapse uncertainty","Patent ≠ deployment.|A pointer ≠ retrieved source.|A model test ≠ production evidence.","U")
d.note(612,479,540,125,"Reproducible reasoning","Record competing hypotheses,|predefined falsifiers, source roots|and the exact temporal scope.","M")
d.finish()

# 11 | Specific worked case.
d=Diagram(11,"worked-hypothesis","A worked investigation: index replacement","One observation, multiple explanations, and evidence that could distinguish them.",762,
          "O-002 establishes Funnel orchestration, not C-009's cutover mechanism. U-02 remains open.",
          ["O-002","C-009","U-02"],keys=("O","H","U"))
d.node(48,158,1104,100,"O-002  /  Funnel orchestrates indexing pipelines","Public OSv2 documentation; does not describe the exact replacement transition","O")
for x,t,s in [(48,"Candidate A","Atomic serving pointer"),(430,"Candidate B","Dual routing"),(812,"Candidate C","Phased scoped cutover")]: d.node(x,320,340,110,t,s,"H")
for x in [218,600,982]:d.arrow([(600,258),(600,289),(x,289),(x,320)],dash=True)
d.label(48,468,"DISCRIMINATING OBSERVATIONS TO SEEK")
for x,t,s in [(48,"Visibility boundary","One switch or several?"),(430,"Version scope","Global or per-resource?"),(812,"Recovery evidence","Which state survives?")]:d.node(x,484,340,99,t,s,"U")
for x in [218,600,982]:d.arrow([(x,430),(x,484)],dash=True)
d.note(48,604,1104,50,"Result","Keep all candidates open until versioned public evidence resolves the alternatives.","N")
d.finish()

# 12 | Formal results, explicitly bounded.
d=Diagram(12,"bounded-models","Formal verification: what was actually tested","Independent finite mathematical experiments; no execution of Palantir's production system.",760,
          "17 model scripts plus runner · evidence/model-replay-local.json · research/REPRODUCTION.md · bounded scope only.",
          ["M-REPLAY"],keys=("M","U"))
for x,t,s in [(48,"Assumptions","Finite domains"),(330,"Enumerate","States / transitions"),(612,"Compare oracle","Check properties"),(894,"Record results","Pass / counterexample")]:d.node(x,163,258,118,t,s,"M")
for x in xs[:-1]:d.arrow([(x+258,222),(x+282,222)])
for x,y,t,s in [(48,320,"196,608","Epistemic comparisons|0 oracle mismatches"),(430,320,"14,168","Joint-model transitions|0 monitored violations"),(812,320,"296,352","Allocation configurations|0 oracle mismatches")]:
 d.node(x,y,340,130,t,s,"M")
d.node(48,475,532,113,"17 / 17 passing","Bounded suite at publication","M")
d.node(612,475,540,113,"17,668 counterexamples","Intentionally weakened warm-start variant","M")
d.note(48,609,1104,42,"LIMIT: finite models and chosen oracles — not production proof or unbounded correctness.","","U")
d.finish()

# 13 | Clear boundary between inquiry and own reference-design materials.
d=Diagram(13,"research-layers","Three layers of the PALPATINE research","Do not confuse public documentation, inferred explanations and independent formal design.",719,
          "Public research snapshot · see evidence/, reconstruction/, architecture/, specs/ and research/.",
          ["O-001","O-002","O-003","O-004","O-005","M-REPLAY"])
d.node(48,159,1104,108,"01  Public observations","Five published contracts · 126 source pointers (most not reverified)","O")
d.arrow([(600,267),(600,297)],dash=True,label="constrains, not proves",labelpos=(756,286))
d.node(48,297,1104,108,"02  Reconstruction and unknowns","24 hypotheses / unknowns · 12 open questions · alternatives and falsifiers","H")
d.arrow([(600,405),(600,435)],dash=True,label="motivates experiments",labelpos=(753,424))
d.node(48,435,1104,108,"03  Independent formal design","Reference architecture · contracts · 17 bounded executable models","M")
d.note(48,565,1104,48,"No identity claim: the third layer is neither Palantir source code nor evidence of its hidden implementation.","","U")
d.finish()

(OUT/"index.json").write_text(json.dumps({"schema_version":1,"figures":records},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"Generated {len(records)} diagrams in {OUT}")
