"""Build an offline HTML preview from the same public static pages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import os,base64,re,json,sys
ROOT=Path(__file__).resolve().parent.parent
PATHS=['index.html','es/index.html','research/index.html','es/research/index.html','publications/index.html','publicaciones/index.html','teaching/index.html','es/teaching/index.html','cv/index.html','es/cv/index.html','data-code/index.html','es/data-code/index.html','clases-mercado/index.html']
class Audit(HTMLParser):
 def __init__(self): super().__init__();self.links=[];self.h1=0;self.images=[]
 def handle_starttag(self,t,a):
  if t=='h1':self.h1+=1
  if t=='img':self.images.append(dict(a))
  for k,v in a:
   if k in ('href','src') and v and not urlparse(v).scheme and not v.startswith('#'):self.links.append(v)
data={}; pdf_count=set()
for page in PATHS:
 p=Audit();html=(ROOT/page).read_text();p.feed(html);assert p.h1==1,page
 assert not p.images,page
 for u in p.links:
  loc=(ROOT/page).parent.joinpath(u).resolve();assert loc.is_file(),(page,u)
  if loc.suffix=='.pdf':pdf_count.add(loc)
 body=re.search(r'<body>(.*?)</body>',html,re.S)[1]
 def convert(m):
  attr,url=m.group(1),m.group(2)
  if url.startswith(('mailto:','http','#')):return m[0]
  rel=os.path.normpath(os.path.join(os.path.dirname(page),url))
  if rel in PATHS:return f'{attr}="#{rel}"'
  if rel.endswith('.pdf'):return f'{attr}="#" data-pdf="{rel}"'
  return f'{attr}="https://fernandezpab.github.io/{rel}"'
 data[page]={'lang':'es' if page.startswith(('es/','publicaciones/','clases-mercado/')) else 'en','body':re.sub(r'(href|src)="([^"]+)"',convert,body)}
pdfs={str(p.relative_to(ROOT)):base64.b64encode(p.read_bytes()).decode() for p in pdf_count}
css=(ROOT/'assets/css/pablo.css').read_text().replace('relief.png','data:image/png;base64,'+base64.b64encode((ROOT/'assets/css/relief.png').read_bytes()).decode())
doc='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Vista previa · Pablo Fernández</title><style>'''+css+'''</style></head><body><div id="preview">'''+data['index.html']['body']+'''</div><script>const pages='''+json.dumps(data,ensure_ascii=False).replace('</','<\\/')+''';const pdfs='''+json.dumps(pdfs)+''';
function render(){let p=decodeURIComponent(location.hash.slice(1));if(!pages[p])p='index.html';document.documentElement.lang=pages[p].lang;document.getElementById('preview').innerHTML=pages[p].body;window.scrollTo(0,0);window.dispatchEvent(new Event('grafito:render'));}
window.addEventListener('hashchange',()=>{if(!['#main','#about'].includes(location.hash))render()});document.addEventListener('click',e=>{const a=e.target.closest('[data-pdf]');if(a){e.preventDefault();const bytes=Uint8Array.from(atob(pdfs[a.dataset.pdf]),c=>c.charCodeAt(0));const blob=new Blob([bytes],{type:'application/pdf'});const url=URL.createObjectURL(blob);window.open(url,'_blank');}});render();\n'''+(ROOT/'assets/js/grafito-reveal.js').read_text()+'''</script></body></html>'''
Path(sys.argv[1]).write_text(doc)
print(f'Validated {len(PATHS)} photo-free static pages, {len(pdf_count)} distinct local PDF links.')
