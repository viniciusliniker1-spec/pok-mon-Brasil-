import numpy as np,sys,json,struct,re
S='/tmp/claude-0/s/032453793863/scratchpad/'; sys.path.insert(0,S)
R=json.load(open(S+'tri/mid/lista.json'))
def eventos(f):
    d=open(f,'rb').read(); p=14; div=struct.unpack('>H',d[12:14])[0]; out=[]; q=500000
    while p<len(d):
        n=struct.unpack('>I',d[p+4:p+8])[0]; i=p+8; e=i+n; t=0; on={}
        while i<e:
            v=0
            while 1:
                c=d[i]; i+=1; v=v<<7|c&127
                if c<128: break
            t+=v; s=d[i]
            if s==255:
                if d[i+1]==0x51: q=int.from_bytes(d[i+3:i+6],'big')
                i+=3+d[i+2]
            elif s>>4==0xC: i+=2
            else:
                if s>>4==9: on[(s&15,d[i+1])]=t
                elif s>>4==8: out.append((s&15,d[i+1],on.pop((s&15,d[i+1]),t),t))
                i+=3
        p=e
    return [(c,k,a*q/div/1e6,b*q/div/1e6) for c,k,a,b in out]
for r in R:
    a=np.fromfile(f'{S}tri/wav/{r[0]}.raw','<i2').reshape(-1,2).mean(1); ev=[x for x in eventos(f'{S}tri/mid/mus_br_{r[0]}.mid') if x[0]==0 and x[3]<11.5]
    # atraso: BGM começa ~? procura melhor deslocamento
    first=np.argmax(np.abs(a)>600)/32768; best=[]
    ok=tot=0; dif=[]
    N=4096; F=np.fft.rfftfreq(N*4,1/32768)
    for c,k,t0,t1 in ev:
        if t1-t0<.09: continue
        s=int((t0+first-min(x[2] for x in ev)*0+.02)*32768); w=a[s:s+N]
        if len(w)<N: continue
        X=np.abs(np.fft.rfft(w*np.hanning(N),N*4)); g=[X[(F>440*2**((k+j-69-.4)/12))&(F<440*2**((k+j-69+.4)/12))].max(initial=0)+.5*X[(F>880*2**((k+j-69-.4)/12))&(F<880*2**((k+j-69+.4)/12))].max(initial=0) for j in range(-6,7)]
        dif.append(int(np.argmax(g))-6); tot+=1
    if tot: u,n=np.unique(dif,return_counts=True); print(r[0],tot,'certas %d%%'%(100*(np.array(dif)==0).mean()),'mais comum',u[n.argmax()])
