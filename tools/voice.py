# Records Word Hunt's reading voice with Kokoro 1.0 (Apache 2.0, voice af_heart) and checks each clip with Whisper.
# Usage: python3 voice.py <kokoro folder> <whisper folder> <output voice.js>. Needs: pip install sherpa-onnx==1.12.26 lameenc numpy
# ONLY="cat dog" records just those; JOBS sets how many run at once. The words come from words.js.
import sys,re,base64,os,threading,numpy as np,sherpa_onnx as so,lameenc
K,W,OUT=sys.argv[1:4];HERE=os.path.dirname(os.path.abspath(__file__))
src=open(HERE+'/../words.js',encoding='utf8').read()
words=[m for block in re.findall(r"',`(.*?)`",src,re.S) for l in block.strip().split('\n') for m in re.findall(r'[a-z]+',l.split(': ')[1])]
SAY={'_read':'Read the word.','_hear':'Which word says...','_says':'This word says...','_oops':'Oh, not that one.','_later':"That's okay! We'll read it again soon.",'_great':'Great reading!','_super':'Super reading!','_wow':'Wow, you read it!','_did':'You did it!','_fixed':'You got it this time!','_store':'Welcome to the star store!','_more':'You need more stars for that one.','_yours':"It's yours!",'_prize':'You finished the whole world! Here is a prize for you!','_words':'Here are all the words you found!','_s0':"Good try! Let's read those words again.",**{f'_s{n}':f'You got {w} star{"s" if n!=1 else ""}!' for n,w in enumerate(['','one','two','three','four','five']) if n}}
SPELL={'read':'reed','lead':'leed'} # said the way a child is asked to read them
NUM={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten'}
SOUND={}
for l in open(K+'/lexicon-us-en.txt',encoding='utf8'):
    a=l.split();SOUND.setdefault(a[0].lower(),re.sub('[ˈˌ]','',''.join(a[1:])))
same=lambda h,w:h==w or (h in SOUND and SOUND[h]==SOUND.get(SPELL.get(w,w),'-'))
VOICE_ID=int(os.environ.get('SID','3'))
def tts():return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K+'/model.onnx',voices=K+'/voices.bin',tokens=K+'/tokens.txt',data_dir=K+'/espeak-ng-data',lexicon=K+'/lexicon-us-en.txt'),num_threads=2)))
def asr():return so.OfflineRecognizer.from_whisper(encoder=W+'/base.en-encoder.int8.onnx',decoder=W+'/base.en-decoder.int8.onnx',tokens=W+'/base.en-tokens.txt',num_threads=2)
def trim(a,r):
    e=np.abs(a);k=int(r*.01);env=np.convolve(e,np.ones(k)/k,'same');on=np.where(env>.003)[0]
    a=a[max(0,on[0]-int(r*.04)):on[-1]+int(r*.09)].copy();f=int(r*.012);a[:f]*=np.linspace(0,1,f);a[-3*f:]*=np.linspace(1,0,3*f);return a*(.8/np.abs(a).max())
Z=lambda r,x:np.zeros(int(r*x),np.float32)
last=lambda h:(lambda t:NUM.get(t,t))((re.findall(r"[a-z0-9]+",h.lower().replace("'",''))or[''])[-1])
# the gap after the question always falls at about the same time: every quiet dip near there is a place the word could start, earliest first
# (in "spoon" the quietest point is inside the word, between s and p, so the caller listens to each cut)
def cuts(x,r,at):
    k=int(r*.01);e=np.array([np.sqrt((x[i:i+k]**2).mean()) for i in range(0,len(x)-k,k)]);sm=np.convolve(e,np.ones(3)/3,'same')
    a,b=max(1,int(at*100)-22),min(len(sm)-15,int(at*100)+30);out=[]
    for m in range(a,b):
        if sm[m]<=.014 and sm[m]<=sm[m-1] and sm[m]<sm[m+1]:
            lim=max(.0025,sm[m]*1.6);n=m
            while n<len(e)-1 and not (e[n]>lim and e[n+1]>lim):n+=1
            y=x[max(m*k,n*k-int(r*.03)):]
            if len(y)>r*.2 and np.abs(y).max()>.05:out.append(trim(y,r))
    return out
def work(jobs,res,lock):
    t,a=tts(),asr()
    def gen(x,s):g=t.generate(x,sid=VOICE_ID,speed=s);return np.array(g.samples,dtype=np.float32),g.sample_rate
    def hear(x,r):s=a.create_stream();s.accept_waveform(r,np.concatenate([Z(r,.3),x,Z(r,.5)]));a.decode_stream(s);return s.result.text.strip()
    says,r=gen('This word says...',.88);says=trim(says,r)
    asks=[('Can you read this word?',.85),('What does this word say?',.85),('Do you know this word?',.8),('Can you read this one?',.9),('Can you read this word?',.75),('What is this word?',.8),('Read this word with me.',.85),('What does this say?',.78)]
    # how long each question takes on its own
    ends=[]
    for q,v in asks:x,_=gen(q,v);ends.append(np.where(np.abs(x)>.01)[0][-1]/r)
    while True:
        with lock:
            if not jobs:return
            w=jobs.pop(0)
        if w[0]=='_':c,r=gen(SAY[w],.9);c=trim(c,r);res[w]=(c,r,hear(c,r),True);continue
        sp,best=SPELL.get(w,w),None
        for (q,v),at in zip(asks,ends):
            x,r=gen(f'{q} {sp.capitalize()}.',v);full=None
            for c in cuts(x,r,at):
                if not .34<len(c)/r<1.5:continue
                h=hear(np.concatenate([says,Z(r,.22),c]),r)
                if same(last(h),w):best=(c,r,h,True);break
                if full is None:full=same(last(hear(x,r)),w)
                # second best: heard right in the whole recording
                if best is None or (full and not best[2].startswith('(whole)')):best=(c,r,('(whole) ' if full else '')+h,False)
            if best and best[3]:break
        res[w]=best
def mp3(c,r):
    e=lameenc.Encoder();e.set_bit_rate(48);e.set_in_sample_rate(r);e.set_channels(1);e.set_quality(2);e.silence();return bytes(e.encode((c*32767).astype(np.int16).tobytes())+e.flush())
if __name__=='__main__':
    only=os.environ.get('ONLY');jobs=only.split() if only else list(SAY)+words;every=list(jobs);res={};lock=threading.Lock()
    ts=[threading.Thread(target=work,args=(jobs,res,lock)) for _ in range(int(os.environ.get('JOBS','2')))];[x.start() for x in ts];[x.join() for x in ts]
    for k in every:
        x=res.get(k)
        if x is None:print('MISSING',k)
        elif k[0]=='_' or not x[3]:print('phrase' if k[0]=='_' else 'UNSURE',k,'| heard:',x[2],'| s',round(len(x[0])/x[1],2))
    open(OUT,'w').write('// Recorded reading voice, made by tools/voice.py: one clip per word, and _x phrases; all mp3 in base64\nwindow.VOICE={\n'+',\n'.join(f'"{k}":"{base64.b64encode(mp3(*res[k][:2])).decode()}"' for k in sorted(res) if res[k])+'\n};\n')
    print(len(res),'clips',os.path.getsize(OUT)//1024,'KB')
