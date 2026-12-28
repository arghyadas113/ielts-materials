import re,html
ADD={'pretend':['pretension'],'truth':['true'],'bravery':['brave'],'flight':['fly'],'speech':['speak'],'belief':['believe'],'proof':['prove'],'hatred':['hate'],'service':['serve'],'burial':['bury'],'solid':['solidity']}
MOVE=set()  # remove wrong form from this entry
h=open('index.html').read()
rows=re.findall(r'<th scope="row" class="hw"><span class="word" lang="en">([^<]*)</span>',h)
heads=set(html.unescape(x).lower() for x in rows)
forms=set()
for f in re.findall(r'Other forms:</span>([^<]*)',h):
    for x in f.split(','): forms.add(html.unescape(x).strip().lower())
for e,f in MOVE: forms.discard(f)
added=0; skipped=[]
def edit(m):
    global added
    w=html.unescape(m.group(1)).lower(); th=m.group(0)
    fm=re.search(r'<span class="fam" lang="en"><span class="fam-l">Other forms:</span> ([^<]*)</span>',th)
    cur=[html.unescape(x).strip() for x in fm.group(1).split(',')] if fm else []
    cur=[x for x in cur if (w,x.lower()) not in MOVE]
    new=[]
    for x in ADD.get(w,[]):
        if x in heads or (x in forms) or x in [c.lower() for c in cur]: skipped.append((w,x)); continue
        new.append(x); forms.add(x); added+=1
    if not new and not any((w,f) in MOVE for f in [c.lower() for c in cur]+[t for e,t in MOVE if e==w]): return th
    lst=cur+new
    span=f'<span class="fam" lang="en"><span class="fam-l">Other forms:</span> {html.escape(", ".join(lst))}</span>' if lst else ''
    if fm: return th.replace(fm.group(0),span)
    return th.replace('</th>',span+'</th>')
h=re.sub(r'<th scope="row" class="hw"><span class="word" lang="en">([^<]*)</span>.*?</th>',edit,h,flags=re.S)
open('index.html','w').write(h)
print('added',added,'skipped',skipped)
