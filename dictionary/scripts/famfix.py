import re,html
ADD={
'acceptable':['acceptability'],'adapt':['adaptive'],'advantageous':['advantage'],'adventurous':['adventure'],'advertise':['advertisement'],
'appropriate':['appropriation'],'archaic':['archaism'],'archetype':['archetypal'],'artificial':['artificiality'],'assiduous':['assiduity'],
'attentive':['attention'],'barbaric':['barbarity'],'belligerent':['belligerence'],'biodegradable':['biodegradability','biodegrade'],
'bombard':['bombardment'],'breathe':['breath','breathable'],'capitalise':['capitalisation'],'captivate':['captivation'],'cataclysm':['cataclysmic'],
'central':['centrality'],'classic':['classicism'],'coincide':['coincident'],'collective':['collection','collector'],'collusion':['collusive'],
'comedy':['comedic'],'command':['commandment'],'communicate':['communicable'],'complacent':['complacence'],'complain':['complainant'],
'conduct':['conductive'],'conglomerate':['conglomeration'],'construct':['constructive'],'contest':['contestable'],
'continuity':['continue','continual','continuous','continuation'],'convenience':['convenient'],'correspond':['correspondence'],
'curtail':['curtailment'],'declare':['declarative'],'deduction':['deductible'],'deliberate':['deliberative'],'depression':['depressive'],
'desert':['desertion','deserter'],'destruction':['destructible'],'dialect':['dialectal'],'dichotomy':['dichotomous'],'differentiate':['differential'],
'digest':['digestible'],'discord':['discordant'],'disparage':['disparagement'],'disproportionate':['disproportion'],'doctrine':['doctrinal'],
'dogmatic':['dogmatism'],'domestic':['domesticity'],'egocentric':['egocentricity'],'equip':['equipment'],'exchange':['exchangeable'],
'executive':['execute','execution'],'external':['externality'],'figure':['figurative'],'final':['finalise','finality'],'flammable':['flammability'],
'formal':['formalise'],'fraction':['fractional'],'garrulous':['garrulity'],'govern':['government'],'harmony':['harmonic'],'hegemony':['hegemonic'],
'homicide':['homicidal'],'hormone':['hormonal'],'hydroelectric':['hydroelectricity'],'incentive':['incentivise'],'indigent':['indigence'],
'individual':['individualise'],'individualism':['individualist'],'induction':['inductive'],'inflate':['inflatable'],'inhabit':['inhabitable'],
'integrate':['integrative'],'intercept':['interception'],'internal':['internalise'],'international':['internationalise'],'interpret':['interpretive'],
'interrogate':['interrogative'],'inventive':['invent','invention'],'knowledgeable':['knowledge'],'locality':['local','localise'],'luxurious':['luxuriate'],
'lyric':['lyricism'],'materialise':['materialisation'],'memorial':['memorialise'],'minimise':['minimisation'],'monotonous':['monotone'],'moral':['moralise'],
'musical':['music','musicality'],'obligation':['obligate'],'observation':['observable'],'operate':['operative'],'orchestra':['orchestration'],
'originate':['origination'],'overstate':['overstatement'],'peace':['peaceable'],'perpetual':['perpetuity'],'personality':['personal','personalise'],
'perverse':['perversion'],'position':['positional'],'posture':['postural'],'practical':['practicability'],'presentation':['presentable'],
'preventive':['preventative'],'product':['production'],'prolong':['prolongation'],'prototype':['prototypical'],'reciprocal':['reciprocity'],
'reconcile':['reconcilable'],'reduction':['reductive'],'reflex':['reflexive'],'reproduce':['reproducible'],'repulsive':['repulsion','repulse'],
'reputable':['repute'],'reserve':['reservation'],'resplendent':['resplendence'],'retrospective':['retrospection'],'ruminate':['ruminative'],
'seasonal':['seasonality'],'sensation':['sensational'],'sensitive':['sensitise'],'submerge':['submergence'],'support':['supportable'],
'surmount':['surmountable'],'symmetry':['symmetric'],'taxonomy':['taxonomic'],'topography':['topographical'],'translation':['translatable'],
'treatment':['treatable'],'underestimate':['underestimation'],'whimsical':['whimsy'],'cheerful':['cheer'],'clinical':['clinic'],'coastal':['coast'],
'comical':['comic'],'effective':['effect'],'effortless':['effort'],'environmental':['environment'],'faithful':['faithfulness'],'forceful':['force'],
'fruitful':['fruit','fruitless'],'labourer':['labour'],'learner':['learn'],'mastery':['master'],'motionless':['motion'],'motorist':['motor'],
'occupy':['occupation'],'respondent':['respond'],'secretive':['secret'],'sufferer':['suffer'],'thoughtful':['thought','thoughtless'],
'creativity':['create'],
}
MOVE={('creature','create')}  # remove wrong form from this entry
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
