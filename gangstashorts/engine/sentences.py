import json,sys,re
w=json.load(open(sys.argv[1]+'/words.json'))
sents=[];cur=[]
for i,x in enumerate(w):
    cur.append(i)
    if re.search(r'[.!?]["”’)]*$',x['w']): sents.append(cur);cur=[]
if cur: sents.append(cur)
for k,s in enumerate(sents):
    a,b=w[s[0]]['s'],w[s[-1]]['e']
    print(f"{k:3d} {a:6.1f}-{b:6.1f} ({b-a:4.1f}) "+' '.join(w[i]['w'] for i in s))
