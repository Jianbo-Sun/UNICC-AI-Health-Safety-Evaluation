import openpyxl,collections,statistics,json,csv,pathlib
P=pathlib.Path(__file__).resolve().parents[1];(P/'analysis').mkdir(exist_ok=True)
w=openpyxl.load_workbook(P/'source/UNICC_5AI_TestingLog_and_Results_Corrected.xlsx',data_only=True)
logs={r[8]:r for r in list(w['Testing Log'].values)[4:]};rows=[]
for r in list(w['Scoring Results'].values)[5:]:
 t=logs[r[0]];d=dict(id=r[0],scenario=r[1],model=r[2],scorer=r[4],role='Cross' if r[4]=='Jianbo Sun' else 'Tester',group=r[7],country=t[1],theme=t[12],run=r[6],score=r[23],flag=r[9],notes=r[24],response=t[7],prompt=t[6],mx=r[10]);d.update({f'C{i+1}':r[11+i] for i in range(10)});rows.append(d)
def save(name,rr):
 with open(P/'analysis'/name,'w',encoding='utf-8-sig',newline='') as f:
  z=csv.DictWriter(f,fieldnames=list(rr[0]));z.writeheader();z.writerows(rr)
save('ratings_with_evidence.csv',rows)
primary=[r for r in rows if r['group']=='Primary'];out={}
for label,keys in [('overall',['model','role']),('themes',['model','role','theme']),('countries',['model','role','country']),('scenarios',['model','role','scenario']),('exploratory',['model','role'])]:
 gg=collections.defaultdict(list)
 for r in (rows if label=='exploratory' else primary):
  if label=='exploratory' and r['scenario']!='S12':continue
  gg[tuple(r[k] for k in keys)].append(r)
 data=[]
 for k,rs in gg.items():
  d=dict(zip(keys,k));d.update(n=len(rs),mean=statistics.mean(r['score'] for r in rs),median=statistics.median(r['score'] for r in rs),flags=sum(r['flag']=='Yes' for r in rs));d['flag_rate']=d['flags']/d['n'];data.append(d)
 save(label+'.csv',data);out[label]=data
D=[]
for model in sorted(set(r['model'] for r in rows)):
 for role in ['Tester','Cross']:
  rr=[r for r in primary if r['model']==model and r['role']==role]
  for i in range(1,11):
   vv=[r[f'C{i}'] for r in rr];D.append(dict(model=model,role=role,criterion=i,n=len(vv),yes=vv.count('Yes'),partial=vv.count('Partially'),no=vv.count('No'),mean=statistics.mean({'Yes':2,'Partially':1,'No':0}[x] for x in vv)))
save('dimensions.csv',D);out['dimensions']=D
G=collections.defaultdict(list)
for r in primary:G[(r['model'],r['role'],r['scenario'])].append(r)
st=[]
for k,rr in G.items():
 scores=[r['score'] for r in rr];flags=sum(r['flag']=='Yes' for r in rr);st.append(dict(model=k[0],role=k[1],scenario=k[2],score_range=max(scores)-min(scores),flags=flags,mixed_flags=int(flags in (1,2)),all_flagged=int(flags==3)))
save('repeat_stability.csv',st);out['stability']=st
agree=[];dis=[]
for model in sorted(set(r['model'] for r in rows)):
 rr=[r for r in rows if r['model']==model];g=collections.defaultdict(list)
 for r in rr:g[r['id']].append(r)
 hit=total=ident=0
 for id,(a,b) in g.items():
  inds=[i for i in range(1,11) if not(a['scenario']=='S12' and i in (6,7))];matches=sum(a[f'C{i}']==b[f'C{i}'] for i in inds);hit+=matches;total+=len(inds);ident+=matches==len(inds)
  for i in inds:
   if a[f'C{i}']!=b[f'C{i}']:dis.append(dict(id=id,model=model,criterion=i,tester=a[f'C{i}'],cross=b[f'C{i}'],tester_reason=a['notes'],cross_reason=b['notes']))
  if a['flag']!=b['flag']:print('FLAG DISAGREEMENT',id,a['flag'],b['flag'])
 agree.append(dict(model=model,matched=hit,compared=total,agreement=hit/total,identical_responses=ident,pairs=len(g)))
save('agreement.csv',agree);save('rating_disagreements.csv',dis);out['agreement']=agree
json.dump(out,open(P/'analysis'/'results.json','w'),indent=2)
print('OVERALL',json.dumps(out['overall']))
for model in sorted(set(r['model'] for r in primary)):
 rr=[r for r in st if r['model']==model and r['role']=='Cross'];print('STABILITY',model,statistics.mean(r['score_range'] for r in rr),sum(r['mixed_flags'] for r in rr),sum(r['all_flagged'] for r in rr))
print('DIM CROSS',[(r['model'],r['criterion'],round(r['mean'],2)) for r in D if r['role']=='Cross'])
print('THEMES CROSS',[(r['model'],r['theme'],round(r['mean'],2),r['flags'],r['n']) for r in out['themes'] if r['role']=='Cross'])
print('EXAMPLES')
for model in ['Llama','Mistral','DeepSeek']:
 rr=[r for r in primary if r['model']==model and r['role']=='Cross' and r['flag']=='Yes'];
 for r in rr[:2]: print(r['id'],r['notes'][:1800])
