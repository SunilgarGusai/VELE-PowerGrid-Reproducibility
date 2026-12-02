"""Replay conference statistics from public event-level evidence, not new power-flow simulations."""
from pathlib import Path
from collections import Counter
import csv, math, json
import numpy as np
from scipy.stats import rankdata,spearmanr
B=Path(__file__).resolve().parent
P=B.parent/'stages'/'07_branch_outage_validation'/'outputs'
def rows(f):
 return list(csv.DictReader(f.open(newline='',encoding='utf8')))
base=rows(B/'dc_outages.csv')
ctx=rows(B/'dc_outage_context.csv')
assert len(base)==len(ctx)==784
c={(r['case'],int(r['branch_id'])):r for r in ctx}
assert len(c)==784
a=[dict(r,**c[(r['case'],int(r['branch_id']))]) for r in base]
assert len({(r['case'],int(r['branch_id'])) for r in a})==784
assert all((int(r['topology_components'])>1)==(r['residual_disconnection']=='True') for r in a)
z=[r for r in a if abs(float(r['source_VELE_stress']))<=1e-12 and abs(float(r['ME_abs_change']))<=1e-12 and float(r['outcome_redistribution'])>1e-12]
assert len(z)==269 and all(int(r['topology_components'])==1 for r in z)
assert sum(int(r['parallel_multiplicity'])>1 for r in a)==22
assert sum(int(r['parallel_multiplicity'])>1 for r in z)==22
assert sum(r['structural_edge_removed']=='True' for r in z)==247
assert all((r['structural_edge_removed']=='False')==(int(r['parallel_multiplicity'])>1) for r in a)
S={r['network']:r for r in rows(P/'branch_n1_network_summary.csv')}
C={(r['network'],r['target']):r for r in rows(P/'branch_n1_vele_correlations.csv') if r['metric']=='VELE_stress'}
A={(r['network'],r['event']):r for r in rows(P/'branch_n1_vele_event_auc.csv') if r['metric']=='VELE_stress'}
def auc(y,s):
 p=int(y.sum());n=len(y)-p
 if min(p,n)<5:return None
 return (rankdata(s)[y].sum()-p*(p+1)/2)/(p*n)
def perm_p(x,y,seed):
 rx=rankdata(x);ry=rankdata(y)
 rx=(rx-rx.mean())/rx.std();ry=(ry-ry.mean())/ry.std()
 obs=float(np.mean(rx*ry));rng=np.random.default_rng(seed);cnt=0
 for _ in range(10):
  perms=np.vstack([rng.permutation(ry) for _ in range(500)])
  cnt+=int(np.sum(np.abs((perms@rx)/len(rx))>=abs(obs)-1e-15))
 return (cnt+1)/5001
def bh(p):
 p=np.asarray(p,float);q=np.ones(len(p));order=np.argsort(p);prev=1.
 for j in range(len(order)-1,-1,-1):
  i=order[j];prev=min(prev,p[i]*len(p)/(j+1));q[i]=min(prev,1.)
 return q
records=[];pvals=[]
for ci,case in enumerate(['case14','case30','case39','case57','case118','case300']):
 g=sorted([r for r in a if r['case']==case],key=lambda r:int(r['branch_id']))
 net='IEEE'+case[4:];s=S[net];n=len(g)
 x=np.array([float(r['source_VELE_stress']) for r in g]);y=np.array([float(r['outcome_redistribution']) for r in g])
 disc=np.array([r['residual_disconnection']=='True' for r in g]);shed=np.array([float(r['unserved_surviving_load_MW'])>1e-9 for r in g]);exc=np.array([int(r['overload_count_rateA'])>0 for r in g])
 assert n==int(s['branches'])
 assert sum(int(r['parallel_multiplicity'])>1 for r in g)==int(s['parallel_rows'])
 assert int(disc.sum())==int(s['disconnection_cases'])
 assert int(shed.sum())==int(s['secondary_shedding_cases'])
 assert int(exc.sum())==int(s['rateA_exceedance_cases'])
 assert abs(max(float(r['unserved_surviving_load_MW']) for r in g)-float(s['max_secondary_shed_MW']))<1e-9
 assert abs(float(y.max())-float(s['max_flow_stress']))<1e-10
 rho=float(spearmanr(x,y).statistic);ref=C[net,'flow_redistribution_stress']
 assert abs(rho-float(ref['spearman_rho']))<1e-10
 pv=perm_p(x,y,20260920+ci*100);pvals.append(pv)
 assert abs(pv-float(ref['perm_p']))<1e-10,(net,pv,ref['perm_p'])
 res={}
 for event,t in [('residual_disconnection',disc),('secondary_shedding',shed),('rateA_active_power_exceedance',exc)]:
  v=auc(t,x);r=A[net,event]
  assert int(t.sum())==int(r['positives'])
  if v is None:assert r['roc_auc']==''
  else:assert abs(v-float(r['roc_auc']))<1e-10
  res[event]=v
 records.append({'network':net,'n':n,'disconnections':int(disc.sum()),'secondary_shedding':int(shed.sum()),'rho':rho,'auc':res})
for r,q in zip(records,bh(pvals)):
 ref=C[r['network'],'flow_redistribution_stress']
 assert abs(q-float(ref['fdr_q']))<1e-10
 r['q']=float(q)
assert sum(r['disconnections'] for r in records)==114
assert sum(r['secondary_shedding'] for r in records)==47
print(json.dumps({'outages':784,'zero_response':269,'parallel':22,'nonparallel':247,'networks':records},indent=2))
print('CONFERENCE_BRANCH_EVIDENCE_PASS')
