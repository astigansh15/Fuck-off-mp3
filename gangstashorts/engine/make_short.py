"""Cut an under-60s vertical from a finished project by sentence numbers (see sentences.py).
usage: python3 make_short.py <proj> <prefix> "0-2,6,8,77-82,114"
Writes <proj>/<prefix>_SHORT.mp4 (cover frame + watermark + graded, same standard as FINAL)."""
import json,sys,re,os,subprocess,shutil,glob
R='/home/user/gangstashorts'
proj,P,spec=sys.argv[1:4]
D=f'{R}/{proj}'; w=json.load(open(D+'/words.json'))
sents=[];cur=[]
for i,x in enumerate(w):
    cur.append(i)
    if re.search(r'[.!?]["”’)]*$',x['w']): sents.append(cur);cur=[]
if cur: sents.append(cur)
idx=[]
for part in spec.split(','):
    a,_,b=part.partition('-'); idx+=list(range(int(a),int(b or a)+1))
# group consecutive sentences
groups=[];g=[idx[0]]
for k in idx[1:]:
    if k==g[-1]+1: g.append(k)
    else: groups.append(g); g=[k]
groups.append(g)
segs=[]
for g in groups:
    fw,lw=sents[g[0]][0],sents[g[-1]][-1]
    s=w[fw]['s']-0.12
    if fw>0: s=max(s,w[fw-1]['e']+0.02)
    e=w[lw]['e']+0.35
    if lw+1<len(w): e=min(e,w[lw+1]['s']-0.05)
    segs.append((max(0,s),e))
dur=sum(e-s for s,e in segs)
print('segments',[(round(s,2),round(e,2)) for s,e in segs],'speech total',round(dur,2),'final',round(dur+0.3,2))
assert dur+0.3<90.5, 'too long'
S=D+'/short'; shutil.rmtree(S,ignore_errors=True); os.makedirs(S+'/slides')
src=D+'/silent_tmp.mp4'
PRE=os.environ.get('PRERENDERED')
sl=sorted(glob.glob(D+'/slides/*.mp4'))
if not PRE and (not os.path.exists(src) or os.path.getmtime(src)<max(map(os.path.getmtime,sl))):
    open(S+'/c.txt','w').write(''.join(f"file '{f}'\n" for f in sl))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',S+'/c.txt','-c','copy',src],check=True)
parts=[]
for i,(s0,e0) in enumerate(segs):
    pv=f'{S}/v{i}.mp4'; pa=f'{S}/a{i}.wav'
    if PRE: shutil.copy(f'{PRE}/v{i}.mp4',pv)
    else: subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{s0:.3f}','-i',src,'-t',f'{e0-s0:.3f}','-an','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-r','30',pv],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{s0:.3f}','-i',D+'/narration.wav','-t',f'{e0-s0:.3f}','-af',f'afade=t=in:d=0.03,afade=t=out:st={e0-s0-0.04:.3f}:d=0.04','-ar','48000','-ac','1',pa],check=True)
    parts.append((pv,pa))
open(S+'/cv.txt','w').write(''.join(f"file '{v}'\n" for v,a in parts))
open(S+'/ca.txt','w').write(''.join(f"file '{a}'\n" for v,a in parts))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',S+'/cv.txt','-c','copy',S+'/slides/cut.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',S+'/ca.txt','-c','copy',S+'/narration.wav'],check=True)
for v,a in parts: os.remove(v); os.remove(a)
beat=glob.glob(D+'/music/*.wav')[0]
subprocess.run(['python3',R+'/engine/mix_audio.py',S,beat,f'{dur:.3f}'],check=True,stdout=subprocess.DEVNULL)
th=f'{D}/{P}_thumbnail_vertical_1080x1920.jpg'
if os.path.exists(th): shutil.copy(th,S)
subprocess.run(['bash',R+'/build_final.sh',f'{proj}/short',P,f'{dur:.3f}'],check=True,env={**os.environ,'AUDIO':'narration_music.wav'})
out=f'{D}/{P}_SHORT.mp4'; shutil.move(f'{S}/{P}_FINAL.mp4',out)
print('OK',out,subprocess.run(['ffprobe','-v','quiet','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip())
