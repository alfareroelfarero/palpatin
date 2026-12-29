#!/usr/bin/env python3
"""Verify exact offline exhibit and execute portable local Node tests."""
import argparse,base64,hashlib,html.parser,json,pathlib,re,subprocess,sys
D=pathlib.Path(__file__).resolve().parent
R=D.parents[1]
def need(v,reason):
 if not v:raise ValueError(reason)
class Parser(html.parser.HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.csp=[];self.ids=[];self.issues=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='meta' and a.get('http-equiv','').lower()=='content-security-policy':self.csp.append(a.get('content',''))
  if 'id' in a:self.ids.append(a['id'])
  if tag in {'iframe','frame','frameset','object','embed','base','link','audio','video','image','portal','applet'}:self.issues.append(tag)
  for k,v in attrs:
   if k.startswith('on'):self.issues.append('inline handler')
   if k in {'href','src','srcset','action','formaction','poster','ping','data','xlink:href','manifest','background','srcdoc'}:
    if not ((v or '').startswith('#') or (tag in ('img','source') and k in ('src','srcset') and (v or '').startswith('data:image/svg+xml;base64,'))):self.issues.append('active url')
def structure(text):
 p=Parser();p.feed(text);need(not p.issues,'active url or tag');need(len(p.ids)==len(set(p.ids)),'duplicate ID')
 need(len(p.csp)==1,'missing CSP')
 scripts=re.findall(r'<script>(.*?)</script>',text,re.S);need(len(scripts)==4,'script count')
 fields={s.strip().split()[0]:s.strip().split()[1:] for s in p.csp[0].split(';') if s.strip()}
 need(all(fields.get(k)==["'none'"] for k in ('default-src','connect-src','object-src','frame-src','worker-src','base-uri','form-action')),'CSP scope')
 hashes={"'sha256-"+base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()+"'" for s in scripts}
 need(set(fields.get('script-src',[]))==hashes,'CSP hash drift')
 need(scripts[0].startswith('window.PALP_DATA=') and scripts[0].endswith(';'),'data script shape')
 d=json.loads(scripts[0][len('window.PALP_DATA='):-1])
 need(len(d['graph']['nodes'])==519 and len(d['graph']['edges'])==526,'graph count')
 need(len(d['trace']['steps'])==18 and d['fixture']['production_side_effect_authority'] is False,'fixture scope')
 need(not re.search(r'https?://',scripts[0]),'external URL in data')
 for name,pin in d['projection_meta']['source_sha256'].items():
  f=(R/name).resolve();need(f.is_relative_to(R) and hashlib.sha256(f.read_bytes()).hexdigest()==pin,'source hash drift')
 need('id="static-fallback"' in text and 'id="interactive" hidden' in text,'no-JS fallback')
 return {'status':'PASS','scripts':4,'graph_nodes':519,'graph_edges':526,'steps':18,'source_files':len(d['projection_meta']['source_sha256']),'scope':'offline structural guards, not runtime browser or exhaustive security'}
def main():
 a=argparse.ArgumentParser();a.add_argument('--self-test',action='store_true');q=a.parse_args()
 text=(D/'index.html').read_text()
 result=structure(text)
 if q.self_test:
  cases=[]
  for label,mut in [('active external link',text.replace('<body>','<body><a href="https://example.invalid">x</a>',1)),('changed script',text.replace('window.PALP_DATA=','window.PALP_DATA= ',1)),('outbound CSP',text.replace("connect-src 'none'","connect-src https:",1)),('duplicate id',text.replace('<body>','<body><div id="main"></div>',1)),('lost static fallback',text.replace('id="static-fallback"','id="fallback-missing"',1))]:
   try:structure(mut)
   except ValueError:cases.append(label)
   else:raise AssertionError('accepted '+label)
  print(json.dumps({'status':'PASS','negative_guards':len(cases),'cases':cases}));return
 commands=[['node','src/test_simulator.js','../../docs/reader-paths/scenario_fixtures.json'],['node','src/test_graph.js','../../reconstruction/provenance/evidence_graph.json'],['node','src/test_frontend_state.js'],['node','src/test_projected.js']]
 logs=[]
 for cmd in commands:
  p=subprocess.run(cmd,cwd=D,capture_output=True,text=True,check=True)
  res=json.loads(p.stdout);need(res.get('status')=='PASS','Node test');logs.append({'command':cmd,'result':res})
 print(json.dumps({**result,'node_checks':logs},ensure_ascii=False))
if __name__=='__main__':main()
