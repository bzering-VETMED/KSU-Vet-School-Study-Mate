"""Build p4-offline.json: every Practical 4 page + image (exact URLs incl. ?v=) for the 'Save offline' button.
Re-run before every push that changes Practical 4 pages."""
import re, os, json, posixpath
from urllib.parse import urlsplit
ROOT=os.path.join(os.path.dirname(__file__),'..'); ROOT=os.path.abspath(ROOT)
KEEP=re.compile(r'(lab2[6-9]|lab3[0-6]|lc2[6-9]|lc3[0-6]|p4|practical4|artery-tree)',re.I)
start='gross-anatomy-practical4.html'
seen=set(); urls=set([start,'index.html']); todo=[start]; photos=set([start,'index.html'])
while todo:
  page=todo.pop(); 
  if page in seen: continue
  seen.add(page); fp=os.path.join(ROOT,page)
  if not os.path.exists(fp): continue
  s=open(fp,encoding='utf-8',errors='ignore').read(); base=posixpath.dirname(page)
  for m in re.finditer(r'''(?:src|href)=["']([^"'#]+)["']''',s):
    u=m.group(1)
    if u.startswith(('http:','https:','data:','mailto:','javascript:','//')): continue
    sp=urlsplit(u); path=posixpath.normpath(posixpath.join(base,sp.path))
    if path.startswith('..') or not os.path.exists(os.path.join(ROOT,path)): continue
    full=path+('?'+sp.query if sp.query else '')
    if page.startswith('p4-study-photos/') or (page==start and 'p4-study-photos/' in path): photos.add(full); photos.add(path) if path.endswith('.html') else None
    if path.endswith('.html'):
      if not KEEP.search(path): continue
      urls.add(full); urls.add(path); todo.append(path)
    else: urls.add(full)
size=sum(os.path.getsize(os.path.join(ROOT,u.split('?')[0])) for u in {x.split('?')[0] for x in urls})
photos=sorted(photos)
json.dump({'photos':photos,'all':sorted(urls)},open(os.path.join(ROOT,'p4-offline.json'),'w'))
psize=sum(os.path.getsize(os.path.join(ROOT,u)) for u in {x.split('?')[0] for x in photos})
print('photos only',len(photos),round(psize/1e6,1),'MB')
print(len(seen),'pages',len(urls),'urls',round(size/1e6,1),'MB')
