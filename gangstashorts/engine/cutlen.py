"""python3 cutlen.py <proj> "spec" -> final length of a short cut (same segment rules as make_short)"""
import json,re,sys
D='/home/user/gangstashorts/'+sys.argv[1]; w=json.load(open(D+'/words.json'))
sents=[];cur=[]
for i,x in enumerate(w):
    cur.append(i)
    if re.search(r'[.!?]["”’)]*$',x['w']): sents.append(cur);cur=[]
if cur: sents.append(cur)
for spec in sys.argv[2:]:
    idx=[]
    for part in spec.split(','):
        a,_,b=part.partition('-'); idx+=list(range(int(a),int(b or a)+1))
    groups=[];g=[idx[0]]
    for k in idx[1:]:
        if k==g[-1]+1: g.append(k)
        else: groups.append(g); g=[k]
    groups.append(g); dur=0
    for g in groups:
        fw,lw=sents[g[0]][0],sents[g[-1]][-1]
        s=w[fw]['s']-0.12
        if fw>0: s=max(s,w[fw-1]['e']+0.02)
        e=w[lw]['e']+0.35
        if lw+1<len(w): e=min(e,w[lw+1]['s']-0.05)
        dur+=e-max(0,s)
    print(spec, round(dur+0.3,2))
