from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import hashlib, subprocess, zipfile,json,csv,io
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs'
class Scan(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set();self.h1=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  for key in ['href','src']:
   if key in a:self.links.append(a[key])
errors=[];pages={}
for path in OUT.rglob('*.html'):
 s=Scan();s.feed(path.read_text());pages[path]=s
 if s.h1!=1:errors.append(f'{path}: expected one h1, got {s.h1}')
for path,s in pages.items():
 for url in s.links:
  u=urlsplit(url)
  if u.scheme or u.netloc:continue
  target=OUT/unquote(u.path.lstrip('/')) if u.path.startswith('/') else path.parent/unquote(u.path)
  if not u.path:target=path
  if target.is_dir():target=target/'index.html'
  if not target.exists():errors.append(f'{path}: missing {url}')
  elif u.fragment and target in pages and u.fragment not in pages[target].ids:errors.append(f'{path}: missing anchor {url}')
for p in (OUT/'assets/models').glob('*.xlsx'):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  assert any(x.startswith('xl/worksheets/sheet') for x in z.namelist())
for p in (OUT/'assets/data').glob('*.zip'):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  for name in z.namelist():
   if name.endswith('.csv'):assert z.read(name)==(OUT/'assets/data'/name).read_bytes(),f'{p}: stale packaged source {name}'
  if p.stem=='subscription-revenue-assurance':
   rows=list(csv.reader(io.StringIO(z.read('subscription_invoices.csv').decode())))
   assert len(rows)==289 and rows[0][0:3]==['Month','Account','Segment'],'Subscription source mismatch'
  if p.stem=='financial-reconciliation':
   source=json.loads((OUT/'data/demos.json').read_text())['reconciliation']['sources']
   for name,spec in source.items():
    filename='recon_'+name.lower().replace(' ','_')+'.csv'
    rows=list(csv.reader(io.StringIO(z.read(filename).decode())))
    assert rows[0]==spec['headers'] and len(rows)-1==len(spec['rows']),f'Reconciliation source mismatch: {name}'
resume=OUT/'assets/Matthew-Koegler-Resume.pdf'
original=subprocess.check_output(['git','show','d06ba395f634d2f6c2e27afa0424b3231cb544f9:docs/assets/Matthew-Koegler-Resume.pdf'],cwd=ROOT)
assert hashlib.sha256(original).digest()==hashlib.sha256(resume.read_bytes()).digest(),'Resume changed'
assert not errors,'\n'.join(errors)
print(json.dumps({'html_pages':len(pages),'internal_links':'passed','archives':'passed','resume_bytes':'unchanged'},indent=2))
