"""python sfx.py vo.mp3 cues.json campuran.mp3 TOTAL_DETIK
cues: [["ting",detik,frekuensi,gain,durasi], ["pop",detik,gain], ["whoosh",detik,durasi,gain,halus],
["knock",detik,gain,frekuensi], ["zzzt",detik], ["boing",detik], ["slide",detik,f_awal,f_akhir,durasi,gain]]"""
import numpy as np,subprocess,wave,sys,json
vo,cues,dst,L=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]);sr=44100;out=np.zeros(int(sr*L));rng=np.random.default_rng(4)
def t(d): return np.arange(int(sr*d))/sr
def add(at,x,g):
    i=int(at*sr);x=x[:len(out)-i];n=min(200,len(x)//2)
    x=x.copy();x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);out[i:i+len(x)]+=x*g
def sweep(f0,f1,d): f=np.linspace(f0,f1,len(t(d)));return np.sin(2*np.pi*np.cumsum(f)/sr)
def ting(at,f=1568,g=.14,d=.5): x=t(d);add(at,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.01*x))*np.exp(-x*9),g)
def pop(at,g=.28): add(at,sweep(320,950,.1)*np.exp(-t(.1)*22),g)
def noise(d,k): n=rng.standard_normal(len(t(d)));return np.convolve(n,np.ones(k)/k,'same')
def whoosh(at,d=.45,g=.22,k=18): add(at,noise(d,k)*np.sin(np.pi*t(d)/d)**2,g)
def knock(at,g=.3,f=140): x=t(.16);add(at,(np.sin(2*np.pi*f*x)+noise(.16,8)*.6)*np.exp(-x*32),g)
def zzzt(a,g=.11,d=.75): x=t(d);add(a,np.sign(np.sin(2*np.pi*95*x))*(np.sin(2*np.pi*19*x)>0)*.6+noise(d,3)*.3,g)
def boing(a,g=.25): x=t(.55);add(a,np.sin(2*np.pi*np.cumsum(230+130*np.sin(2*np.pi*13*x)*np.exp(-x*4))/sr)*np.exp(-x*5),g)
def slide(a,f0,f1,d=.5,g=.15): add(a,sweep(f0,f1,d)*np.exp(-t(d)*3),g)
FX={'ting':ting,'pop':pop,'whoosh':whoosh,'knock':knock,'zzzt':zzzt,'boing':boing,'slide':slide}
for name,at,*args in json.load(open(cues)): FX[name](at,*args)
w=wave.open(dst+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',vo,'-i',dst+'.wav','-filter_complex','[0:a]aresample=44100,apad[v];[v][1:a]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.95:level=false','-b:a','160k',dst],check=True)
