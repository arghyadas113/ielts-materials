import re,html,importlib
src=open('addtopic.py').read(); ns={}
exec(src.split('# 1) insert')[0].replace('from newwords import N','N=[]').replace("h=open('index.html').read()","h=''"),ns)
row=ns['row']
ALL=[]
for m in ['syn_s1','syn_s2','syn_s3']: ALL+=importlib.import_module(m).N
ALL=[e for e in ALL if e[0] not in ('inquiry',)]
h=open('index.html').read()
heads=set(html.unescape(k).strip().lower() for k in re.findall(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',h))
promoted=[]; added=0; skipped=[]
newset={e[0].lower() for e in ALL}
# 1) remove promoted words from other entries' Other forms
def fixfam(m):
    items=[x.strip() for x in html.unescape(m.group(1)).split(',')]
    keep=[x for x in items if x.lower() not in newset]
    if len(keep)==len(items): return m.group(0)
    promoted.extend(x for x in items if x.lower() in newset)
    if not keep: return ''
    return f'<span class="fam" lang="en"><span class="fam-l">Other forms:</span> {html.escape(", ".join(keep))}</span>'
h=re.sub(r'<span class="fam" lang="en"><span class="fam-l">Other forms:</span> ([^<]*)</span>',fixfam,h)
forms=set()
for f in re.findall(r'Other forms:</span>([^<]*)',h):
    for x in f.split(','): forms.add(html.unescape(x).strip().lower())
taken=heads|forms
exs=h.lower()
for e in sorted(ALL,key=lambda e:e[0].lower()):
    w=e[0].lower()
    if w in heads: skipped.append(w); continue
    e=list(e); e[7]=[x for x in e[7] if x.lower() not in taken and x.lower() not in newset]
    for s in e[8]:
        if s[3].lower() in exs: print('EX DUP',w)
    taken.add(w); taken.update(x.lower() for x in e[7])
    L=w[0]; i=h.find(f'id="letter-{L}"'); tb=h.find('<tbody>',i)+7; te=h.find('</tbody>',tb); pos=te
    for m in re.finditer(r'<tr[^>]*>\s*<th scope="row" class="hw"><span class="word" lang="en">([^<]*)</span>',h[tb:te]):
        if html.unescape(m.group(1)).lower()>w: pos=tb+m.start(); break
    h=h[:pos]+row(tuple(e))+'\n'+h[pos:]; added+=1
open('index.html','w').write(h)
print('added',added,'skipped(dup head)',skipped,'promoted from forms',len(promoted),sorted(set(promoted)))
