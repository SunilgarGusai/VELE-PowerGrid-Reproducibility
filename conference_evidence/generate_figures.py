from pathlib import Path
import csv, json, math, hashlib, re
import numpy as np
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D
from PIL import Image
B=Path(__file__).resolve().parent
P=B.parent/'certified_cut_v2'
PUB=B
F=B/'generated_figures';F.mkdir(exist_ok=True)
N='#183B55';T='#347E89';O='#B06A2C';R='#AD4447';G='#66717A';L='#DFE5E8'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'text.color':N,'axes.labelcolor':N,'xtick.color':N,'ytick.color':N,'pdf.fonttype':42,'svg.fonttype':'none'})
manifest=[]
def save(fig,name):
 for ext,kw in [('png',{'dpi':500}),('svg',{}),('pdf',{})]:
  fig.savefig(F/(name+'.'+ext),bbox_inches='tight',pad_inches=.045,facecolor='white',**kw)
 plt.close(fig)
 p=F/(name+'.png');manifest.append({'name':name,'pixels':Image.open(p).size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
def clean(a):
 a.set_axisbelow(True);a.grid(axis='x',color=L,lw=.6)
 for s in ['top','right','left']:a.spines[s].set_visible(False)
 a.spines['bottom'].set_color(L);a.tick_params(axis='y',length=0,pad=3)
# Fig 1 exact toy example.
g=nx.cycle_graph(5);g.add_edge(0,2);h=g.copy();h.remove_edge(0,2)
assert nx.eccentricity(g)==nx.eccentricity(h)==dict.fromkeys(range(5),2)
for v in [g,h]:
 e=np.array(list(nx.eccentricity(v).values()));m=e[:,None]+e[None,:];np.fill_diagonal(m,0);assert np.allclose(np.linalg.eigvalsh(m),[-4,-4,-4,-4,16])
fig,aa=plt.subplots(1,2,figsize=(4.72,2.02))
pos={i:(math.sin(2*math.pi*i/5),math.cos(2*math.pi*i/5)) for i in range(5)}
for j,(a,v) in enumerate(zip(aa,[g,h])):
 a.set_aspect('equal');a.axis('off');a.set_xlim(-1.2,1.2);a.set_ylim(-1.02,1.18)
 nx.draw_networkx_edges(nx.cycle_graph(5),pos,ax=a,edge_color=T,width=1.7)
 if not j:nx.draw_networkx_edges(g,pos,edgelist=[(0,2)],ax=a,edge_color=O,width=2.4)
 nx.draw_networkx_nodes(v,pos,ax=a,node_size=180,node_color='#F1F6F7',edgecolors=N,linewidths=.9)
 nx.draw_networkx_labels(v,pos,labels={i:str(i+1) for i in range(5)},font_size=8,font_color=N,ax=a)
 a.set_title('(a) Intact graph' if j==0 else '(b) Chord (1, 3) removed',fontsize=8.5,fontweight='bold',pad=4)
fig.text(.5,.13,r'$\mathbf{e}=(2,2,2,2,2)$    |    Spectrum: $16,-4,-4,-4,-4$',ha='center',fontsize=8.2)
fig.text(.5,.035,r'$\mathrm{VELE}(G)=\mathrm{VELE}(G-e)=32$',ha='center',fontsize=9.2,fontweight='bold')
fig.subplots_adjust(left=.02,right=.98,top=.85,bottom=.22,wspace=.12)
save(fig,'Fig1_Exact_Invariance')
# Fig 2 independent branches in both cohorts, no implication that DC derives from simple graph.
fig,a=plt.subplots(figsize=(4.72,3.05));a.set(xlim=(0,1),ylim=(0,1));a.axis('off')
def rect(x,y,w,h,lines,c,fs=7.35):
 a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.005,rounding_size=.012',fc='#F7F9FA',ec=c,lw=.9))
 for i,s in enumerate(lines):a.text(x+w/2,y+h*(.72 if i==0 else .29),s,fontsize=fs if i==0 else fs-.45,weight='bold' if i==0 else 'normal',ha='center',va='center')
def arrow(x,y,X,Y,c):
 a.add_patch(FancyArrowPatch((x,y),(X,Y),arrowstyle='-|>',mutation_scale=7,lw=.9,color=c))
for x,c,title,sub,el,ev in [(.015,T,'MATPOWER 8.1','6 systems · 784 outages',('Physical grid','DC redistribution'),('269 / 784','Zero response, positive DC')), (.515,O,'PGLib-OPF v23.07','2 topologies · 536 states',('Rated multigraph','Capacity-cut bound'),('4 / 13','Zero-VELE connected positives'))]:
 rect(x,.82,.47,.14,[title,sub],c,8.1)
 arrow(x+.235,.82,x+.235,.77,c)
 rect(x+.045,.65,.38,.115,['Physical circuit','Outage / intact baseline'],c)
 a.plot([x+.235,x+.235],[.65,.60],color=c,lw=.9)
 a.plot([x+.11,x+.36],[.60,.60],color=c,lw=.9)
 for q in [.11,.36]:arrow(x+q,.60,x+q,.54,c)
 rect(x,.405,.22,.13,['Simple graph','VELE / mean ecc.'],c,7.1)
 rect(x+.25,.405,.22,.13,list(el),c,7.1)
 for q in [.11,.36]:a.plot([x+q,x+q],[.405,.35],color=c,lw=.9)
 a.plot([x+.11,x+.36],[.35,.35],color=c,lw=.9);arrow(x+.235,.35,x+.235,.29,c)
 rect(x,.12,.47,.16,list(ev),c,8)
a.plot([.5,.5],[.105,.97],color=L,lw=.8,ls='--')
a.text(.5,.035,'Distinct source cases and electrical endpoints; no pooled outcomes.',fontsize=7.5,ha='center',va='center',color=G)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
save(fig,'Fig2_Assessment_Framework')
# Fig 3 exact physical cut, nonoverlapping paths and comparison of intact/residual interfaces.
src=P/'inputs'/'api_pglib_opf_case118_ieee__api.m'
s=src.read_text();rows=[[float(x) for x in l.split('%')[0].rstrip(';').split()] for l in re.search(r'mpc.branch\s*=\s*\[([\s\S]*?)\];',s).group(1).splitlines() if l.split('%')[0].strip()]
S={39,40,41,42};rem=[r for i,r in enumerate(rows,1) if i!=52 and r[10]>0]
cut=[(int(r[0]),int(r[1]),r[5]) for r in rem if (int(r[0]) in S)!=(int(r[1]) in S)]
inside=[(int(r[0]),int(r[1])) for r in rem if int(r[0]) in S and int(r[1]) in S]
assert sorted(cut)==[(37,40,140.),(42,49,89.),(42,49,89.)] and sorted(inside)==[(39,40),(40,41),(40,42),(41,42)]
assert rows[51][:2]==[37,39] and rows[51][5]==151
fig,a=plt.subplots(figsize=(4.72,2.75));a.set(xlim=(0,1),ylim=(0,1));a.axis('off')
a.add_patch(FancyBboxPatch((.50,.27),.48,.66,boxstyle='round,pad=.006,rounding_size=.015',fc='#F0F6F7',ec=T,lw=.85,linestyle='--'))
a.text(.74,.89,'Cut S = {39, 40, 41, 42}',fontsize=8.2,weight='bold',ha='center')
a.text(.12,.89,'Outside S',fontsize=8,color=G,ha='center')
pos={37:(.075,.75),49:(.075,.34),39:(.60,.75),40:(.87,.59),41:(.60,.43),42:(.87,.34)}
def path(points,c,lw=1.4,ls='-'):
 a.plot(*zip(*points),color=c,lw=lw,ls=ls,zorder=1,solid_capstyle='round')
for u,v in inside:path([pos[u],pos[v]],T,1.15)
path([pos[37],pos[39]],R,1.25,'--')
path([pos[37],(.17,.59),pos[40]],O,1.65)
# pair routes below bus 41; do not visually join bus 41
path([pos[49],(.20,.29),(.76,.29),pos[42]],O,1.4)
path([pos[49],(.20,.325),(.76,.325),pos[42]],O,1.4)
a.text(.34,.79,'151 MVA (removed)',fontsize=7.2,color=R,ha='center')
a.text(.37,.615,'140 MVA',fontsize=7.5,color=O,ha='center',weight='bold')
a.text(.36,.39,'2 × 89 MVA',fontsize=7.5,color=O,ha='center',weight='bold')
for n,(x,y) in pos.items():
 a.scatter(x,y,s=170,facecolor='white',edgecolor=N,lw=.9,zorder=3);a.text(x,y,str(n),ha='center',va='center',fontsize=7.2,weight='bold',zorder=4)
a.plot([.02,.98],[.245,.245],color=L,lw=.8)
a.text(.25,.20,'Intact interface',ha='center',fontsize=7.5,color=G);a.text(.75,.20,'Residual interface',ha='center',fontsize=7.5,color=G)
a.text(.25,.145,'469 MVA',ha='center',fontsize=10,weight='bold');a.text(.75,.145,'318 MVA',ha='center',fontsize=10,weight='bold',color=O)
a.text(.5,.08,'Demand 378.29 MW − generation 0 MW − import ceiling 318 MW',ha='center',fontsize=7.2)
a.text(.5,.025,'Necessary post-outage curtailment ≥ 60.29 MW',ha='center',fontsize=9,weight='bold',color=O)
fig.subplots_adjust(left=.015,right=.985,top=.995,bottom=.005)
save(fig,'Fig3_Physical_Cut')
# Fig 4 thirteen positive witnesses, descending order, patterned emphasis in grayscale.
p=P/'PHASE18_EXPLICIT_13_CONNECTED_AC_CUT_CERTIFICATES.csv'
rr=list(csv.DictReader(p.open()));assert len(rr)==13
data=sorted([(int(x['branch_id']),float(x['cut_certificate_minimum_shed_MW']),x['VELE_delta_zero'].lower()=='true') for x in rr],key=lambda x:-x[1])
assert {k for k,v,z in data if z}=={52,53,55,173}
fig,a=plt.subplots(figsize=(4.72,2.85))
for i,(k,v,z) in enumerate(data):
 a.barh(i,v,height=.65,color=O if z else T,edgecolor=N if z else 'none',linewidth=.45,hatch='///' if z else None)
 a.text(v+1.4,i,f'{v:.2f}',va='center',fontsize=7.1,weight='bold' if z else 'normal')
a.set_yticks(range(13),[str(k)+(' *' if z else '') for k,v,z in data]);a.invert_yaxis();a.set_xlim(0,108);a.set_xlabel('Necessary curtailment lower bound (MW)',fontsize=8);a.set_ylabel('Circuit ID',fontsize=8)
clean(a);from matplotlib.patches import Patch
a.legend(handles=[Patch(facecolor=O,edgecolor=N,hatch='///',label='Unchanged VELE (*)'),Patch(facecolor=T,label='Changed VELE')],loc='lower center',bbox_to_anchor=(.5,1.01),frameon=False,ncol=2,fontsize=7.3)
fig.subplots_adjust(left=.15,right=.985,top=.88,bottom=.15)
save(fig,'Fig4_Certified_Outages')
# Fig 5 combined panels: event-level recomputation with fractional tie allocation.
dc=list(csv.DictReader((PUB/'dc_outages.csv').open()));assert len(dc)==784
def top(a,k):
 a=np.asarray(a,float);w=np.zeros(len(a));left=k
 for v in sorted(set(a),reverse=True):
  ix=np.flatnonzero(a==v);s=min(1,left/len(ix));w[ix]=s;left-=s*len(ix)
  if left<1e-9:break
 return w
stats=[]
for case in ['case14','case30','case39','case57','case118','case300']:
 g=[r for r in dc if r['case']==case];n=len(g);k=math.ceil(.1*n);z=top([float(r['outcome_redistribution']) for r in g],k)
 count=sum(abs(float(r['source_VELE_stress']))<=1e-12 and float(r['ME_abs_change'])<=1e-12 and float(r['outcome_redistribution'])>1e-12 for r in g)
 vals=[np.dot(top(x,k),z)/k for x in [[float(r['source_VELE_abs_delta']) for r in g],[float(r['ME_abs_change']) for r in g],[float(r['base_abs_flow_MW']) for r in g],[int(r['topology_components'])>1 for r in g]]]
 stats.append((case,n,count,*map(float,vals)))
assert sum(r[2] for r in stats)==269 and all(abs(r[3]-r[4])<1e-12 for r in stats)
fig,(a,b)=plt.subplots(2,1,figsize=(4.72,4.25),gridspec_kw={'height_ratios':[1,1.2]})
y=np.arange(6);labs=[r[0].replace('case','IEEE') for r in stats]
for i,r in enumerate(stats):
 v=100*r[2]/r[1];a.barh(i,v,height=.56,color=T);a.text(v+1.5,i,f'{v:.1f}% ({r[2]}/{r[1]})',va='center',fontsize=7.1)
a.set_yticks(y,labs);a.invert_yaxis();a.set_xlim(0,78);a.set_xticks([0,20,40,60]);a.set_xlabel('Zero-response outages with positive DC redistribution (%)',fontsize=7.6);a.set_title('(a) Structural nonresponse',loc='left',fontsize=8.4,weight='bold');clean(a)
for i,r in enumerate(stats):
 v,f,d=100*r[3],100*r[5],100*r[6]
 b.plot([min(v,f,d),max(v,f,d)],[i,i],color='#C8D0D4',lw=1,zorder=1)
 b.scatter(f,i,s=25,marker='D',color=O,zorder=3);b.scatter(d,i,s=23,marker='s',color=G,zorder=3)
 b.scatter(v,i,s=23,marker='o',facecolor='white',edgecolor=T,linewidth=1.2,zorder=4)
b.set_yticks(y,labs);b.invert_yaxis();b.set_xlim(-4,104);b.set_xticks([0,25,50,75,100]);b.set_xlabel('Expected recall at 10% inspection budget (%)',fontsize=7.6);b.set_title('(b) Comparative screening performance',loc='left',fontsize=8.4,weight='bold');clean(b)
b.legend(handles=[Line2D([0],[0],lw=0,marker='o',markerfacecolor='white',markeredgecolor=T,label='VELE = mean eccentricity'),Line2D([0],[0],lw=0,marker='D',color=O,label='Intact flow'),Line2D([0],[0],lw=0,marker='s',color=G,label='Disconnection')],fontsize=6.9,frameon=False,loc='upper center',bbox_to_anchor=(.5,-.27),ncol=2)
fig.subplots_adjust(left=.17,right=.98,top=.94,bottom=.16,hspace=.63)
save(fig,'Fig5_DC_Disagreement_and_Recall')
(B/'PUBLICATION_VISUAL_AUDIT.json').write_text(json.dumps({'figures':manifest,'dc_summary':stats,'certificates_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'case_sha256':hashlib.sha256(src.read_bytes()).hexdigest()},indent=2))
print('ALL_FIVE_FIGURES_VERIFIED',json.dumps(manifest))
